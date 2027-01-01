// ============================================================================
// Pokemon Codenames – app.js
// Shared Supabase setup, auth, realtime, and logic for all three screens
// (landing / lobby / game). Plain JS, no build step – runs in the browser.
// ============================================================================

const SUPABASE_URL = "https://fjhijkszcugwxtmlbudz.supabase.co";
const SUPABASE_ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImZqaGlqa3N6Y3Vnd3h0bWxidWR6Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODMwMTExODcsImV4cCI6MjA5ODU4NzE4N30.MY29L3dGhgCAyrKS0bx0E30DbwiYHrb75dIzmjKBRZI";

const sb = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

const SESSIONS_KEY = "pc_sessions"; // map of roomId → session
const POLL_MS = 2500; // background self-heal poll interval

// Reliable CDN for Pokemon artwork (jsDelivr mirror of the PokeAPI sprites).
const ART_BASE = "https://cdn.jsdelivr.net/gh/PokeAPI/sprites@master/sprites/pokemon/other/official-artwork";
const SPRITE_BASE = "https://cdn.jsdelivr.net/gh/PokeAPI/sprites@master/sprites/pokemon";

// ----------------------------------------------------------------------------
// App state
// ----------------------------------------------------------------------------
const state = {
  user: null,
  nickname: "",
  roomId: null,
  playerId: null,
  room: null,
  players: [],
  cards: [],
  cardKey: null, // map position -> colour, only populated for clue givers
  channel: null,
  me: null, // players row for the current user
  turnStartRevealed: new Set(), // positions already revealed when this turn's clue arrived
  lastClueWord: null, // tracks clue identity so we snapshot exactly once per clue
  revealedSnapshot: null, // Set of revealed positions from the last render (for reveal animation + sounds)
  _prevClueCount: null, // last seen clue_count (to detect new clues → sound)
  _prevStatus: null, // last seen room.status (to detect game-over → sound)
  _cluePhase: null, // classic mode: {key, at} anchor for the clue-giving timer
};

let lastSignature = null;   // used by the poll to avoid needless re-renders
let statsRequested = false; // record the two-player result only once
let serverOffsetMs = 0;     // (server clock) - (this device's clock)
let aiTurnTimer = null;     // pending "AI is thinking" timeout (vs-AI mode)

// Measure the gap between the Supabase server clock and this device's clock so
// every device shows the same elapsed time no matter how wrong its own clock is.
async function syncServerClock() {
  try {
    const { data, error } = await sb.rpc("server_now");
    if (error) throw error;
    serverOffsetMs = new Date(data).getTime() - Date.now();
  } catch (err) {
    serverOffsetMs = 0;
  }
}

function serverNow() {
  return Date.now() + serverOffsetMs;
}

// ----------------------------------------------------------------------------
// Small DOM helpers
// ----------------------------------------------------------------------------
const $ = (sel, root = document) => root.querySelector(sel);
const $all = (sel, root = document) => Array.from(root.querySelectorAll(sel));

function showScreen(name) {
  $all(".screen").forEach((el) => el.classList.remove("active"));
  $(`#screen-${name}`).classList.add("active");
  if (name === "landing") { renderLandingStreaks(); _refreshPokedexCount(); _maybeShowSavePrompt(); _refreshEvilCta(); _refreshStarterCta(); }
  _applySeasonalEffect();
}

// A win streak still counts as "live" only if the last solve was today or
// yesterday; an older last-solve means a missed day already broke it.
function _liveStreak(pool) {
  const s = _getStreak(pool);
  if (!s.lastDate || !s.lastWon) return 0;
  const gap = _daysApart(s.lastDate, _todayStr());
  return gap >= 0 && gap <= 1 ? s.current : 0;
}
function renderLandingStreaks() {
  const el = $("#daily-streak-line"); if (!el) return;
  const g = _liveStreak("gen1"), m = _liveStreak("mixed");
  const parts = [];
  if (g >= 1) parts.push(`Gen I <strong>🔥 ${g}</strong>`);
  if (m >= 1) parts.push(`All gens <strong>🔥 ${m}</strong>`);
  if (parts.length) {
    el.innerHTML = `Win streak: ${parts.join(" · ")} – solve today's to keep it alive!`;
    el.classList.remove("hidden");
  } else {
    el.textContent = "";
    el.classList.add("hidden");
  }
}

function toast(message) {
  const stack = $("#toast-stack");
  const el = document.createElement("div");
  el.className = "toast";
  el.textContent = message;
  stack.appendChild(el);
  setTimeout(() => el.remove(), 4200);
}

function setRoomPill(code) {
  const pill = $("#room-pill");
  const refresh = $("#refresh-btn");
  if (code) {
    $("#room-pill-code").textContent = code;
    pill.classList.remove("hidden");
    refresh.classList.remove("hidden");
  } else {
    pill.classList.add("hidden");
    refresh.classList.add("hidden");
  }
}

// ----------------------------------------------------------------------------
// Sound effects – synthesized with the Web Audio API (no asset files needed,
// works offline). Controlled by a header toggle, preference saved locally.
// ----------------------------------------------------------------------------
let audioCtx = null;
let soundOn = localStorage.getItem("pc_sound") !== "off"; // default on

function ensureAudio() {
  if (!audioCtx) {
    try { audioCtx = new (window.AudioContext || window.webkitAudioContext)(); } catch { audioCtx = null; }
  }
  return audioCtx;
}

function _tone(freq, dur, type = "sine", gain = 0.15, when = 0) {
  const ctx = ensureAudio();
  if (!ctx) return;
  const t = ctx.currentTime + when;
  const osc = ctx.createOscillator();
  const g = ctx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freq, t);
  g.gain.setValueAtTime(0.0001, t);
  g.gain.exponentialRampToValueAtTime(gain, t + 0.012);
  g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  osc.connect(g);
  g.connect(ctx.destination);
  osc.start(t);
  osc.stop(t + dur + 0.03);
}

function playSound(name) {
  if (!soundOn) return;
  const ctx = ensureAudio();
  if (!ctx) return;
  if (ctx.state === "suspended") ctx.resume();
  switch (name) {
    case "clue":    _tone(523, 0.12, "triangle", 0.12); _tone(784, 0.13, "triangle", 0.12, 0.1); break;
    case "correct": _tone(659, 0.1, "sine", 0.17); _tone(988, 0.15, "sine", 0.17, 0.09); break;
    case "wrong":   _tone(311, 0.24, "sawtooth", 0.12); break;
    case "assassin":_tone(196, 0.5, "sawtooth", 0.18); _tone(147, 0.6, "sawtooth", 0.15, 0.08); break;
    case "ai":      _tone(440, 0.09, "square", 0.07); _tone(370, 0.12, "square", 0.07, 0.08); break;
    case "win":     [523, 659, 784, 1047].forEach((f, i) => _tone(f, 0.17, "triangle", 0.16, i * 0.12)); break;
    case "lose":    [392, 330, 262].forEach((f, i) => _tone(f, 0.22, "sawtooth", 0.14, i * 0.14)); break;
  }
}

function updateSoundToggle() {
  const btn = $("#sound-toggle");
  if (!btn) return;
  btn.textContent = soundOn ? "🔊" : "🔇";
  btn.classList.toggle("sound-off", !soundOn);
}

function initSoundToggle() {
  updateSoundToggle();
  $("#sound-toggle").addEventListener("click", () => {
    soundOn = !soundOn;
    localStorage.setItem("pc_sound", soundOn ? "on" : "off");
    updateSoundToggle();
    if (soundOn) playSound("clue"); // little confirmation blip
  });
}

// ----------------------------------------------------------------------------
// Win-overlay dismissal – remember when a player chose "See the board" so the
// overlay doesn't pop back up when they switch tabs / apps and return.
// ----------------------------------------------------------------------------
const WIN_DISMISS_KEY = "pc_win_dismissed";
function _loadDismissed() {
  try { return new Set(JSON.parse(localStorage.getItem(WIN_DISMISS_KEY) || "[]")); } catch { return new Set(); }
}
function dismissWin(roomId) {
  if (!roomId) return;
  const s = _loadDismissed();
  s.add(roomId);
  localStorage.setItem(WIN_DISMISS_KEY, JSON.stringify([...s]));
}
function isWinDismissed(roomId) {
  return !!roomId && _loadDismissed().has(roomId);
}

// ----------------------------------------------------------------------------
// Local persistence – multi-room session map so users can juggle several games
// ----------------------------------------------------------------------------
function _loadSessionMap() {
  try { return JSON.parse(localStorage.getItem(SESSIONS_KEY) || "{}"); } catch { return {}; }
}

function saveSession() {
  if (!state.roomId) return;
  const map = _loadSessionMap();
  map[state.roomId] = {
    roomId: state.roomId,
    playerId: state.playerId,
    nickname: state.nickname,
    code: state.room?.code || map[state.roomId]?.code || null,
    lastVisited: Date.now(),
  };
  localStorage.setItem(SESSIONS_KEY, JSON.stringify(map));
}

function _removeSession(roomId) {
  const map = _loadSessionMap();
  delete map[roomId];
  localStorage.setItem(SESSIONS_KEY, JSON.stringify(map));
}

function _findSessionForCode(code) {
  if (!code) return null;
  const upper = code.toUpperCase();
  return Object.values(_loadSessionMap()).find((s) => s.code === upper) || null;
}

function _findLastSession() {
  const sessions = Object.values(_loadSessionMap());
  if (!sessions.length) return null;
  return sessions.sort((a, b) => (b.lastVisited || 0) - (a.lastVisited || 0))[0];
}

function _migrateOldSession() {
  const old = localStorage.getItem("pc_session");
  if (!old) return;
  try {
    const parsed = JSON.parse(old);
    if (parsed?.roomId) {
      const map = _loadSessionMap();
      map[parsed.roomId] = { ...parsed, lastVisited: Date.now() };
      localStorage.setItem(SESSIONS_KEY, JSON.stringify(map));
    }
  } catch {}
  localStorage.removeItem("pc_session");
}

function clearSession() {
  if (state.roomId) _removeSession(state.roomId);
  state.roomId = null;
  state.playerId = null;
  state.room = null;
  state.players = [];
  state.cards = [];
  state.cardKey = null;
  state.me = null;
  state.turnStartRevealed = new Set();
  state.lastClueWord = null;
  state.revealedSnapshot = null;
  state._prevClueCount = null;
  state._prevStatus = null;
  state._prevClue = null;
  state._cluePhase = null;
  lastSignature = null;
  statsRequested = false;
  if (state.channel) {
    sb.removeChannel(state.channel);
    state.channel = null;
  }
  setRoomPill(null);
  const overlay = document.getElementById("win-overlay");
  if (overlay) overlay.classList.add("hidden");
}

// ----------------------------------------------------------------------------
// Auth – anonymous sign-in, persisted by supabase-js itself
// ----------------------------------------------------------------------------
async function ensureAuth() {
  const { data } = await sb.auth.getSession();
  if (data.session) {
    state.user = data.session.user;
    return;
  }
  const { data: signInData, error } = await sb.auth.signInAnonymously();
  if (error) {
    console.error(error);
    toast("Couldn't start a session. Try reloading the page.");
    throw error;
  }
  state.user = signInData.user;
}

// Push the current auth token onto the realtime socket. Essential: our tables
// use row-level security scoped to authenticated users, so without the token
// live database-change events get filtered out and never arrive.
async function syncRealtimeAuth() {
  const { data } = await sb.auth.getSession();
  if (data.session?.access_token) {
    sb.realtime.setAuth(data.session.access_token);
  }
}

// ============================================================================
// LANDING SCREEN
// ============================================================================

function initLandingScreen() {
  renderLandingStreaks(); // landing starts active without showScreen, so paint streaks now
  $all('input[name="mode"]').forEach((input) => {
    input.addEventListener("change", () => {
      $all(".radio-chip[data-role='mode']").forEach((chip) =>
        chip.classList.toggle("checked", chip.querySelector("input").checked)
      );
      const vsAi = $('input[name="mode"]:checked')?.value === "two_player_ai";
      $("#ai-difficulty-field").classList.toggle("hidden", !vsAi);
    });
  });

  $all('input[name="ai_difficulty"]').forEach((input) => {
    input.addEventListener("change", () => {
      $all(".radio-chip[data-role='difficulty']").forEach((chip) =>
        chip.classList.toggle("checked", chip.querySelector("input").checked)
      );
    });
  });

  $all(".gen-chip input").forEach((input) => {
    input.addEventListener("change", () => {
      input.closest(".gen-chip").classList.toggle("checked", input.checked);
    });
  });

  $("#create-room-form").addEventListener("submit", handleCreateRoom);
  $("#join-room-form").addEventListener("submit", handleJoinRoom);

  // Daily is the homepage; "play with friends" (create/join a room) is a subpage.
  const goFriends = $("#go-friends-btn");
  if (goFriends) goFriends.addEventListener("click", () => showScreen("friends"));
  $("#hdr-pokedex").addEventListener("click", () => openPokedex());
  $("#hdr-account").addEventListener("click", () => openAccount());
  initAccountScreen();
  const goPokedex = $("#go-pokedex-btn");
  if (goPokedex) goPokedex.addEventListener("click", () => openPokedex());
  const pokedexBack = $("#pokedex-back-btn");
  if (pokedexBack) pokedexBack.addEventListener("click", () => showScreen("landing"));
  const friendsBack = $("#friends-back-btn");
  if (friendsBack) friendsBack.addEventListener("click", () => showScreen("landing"));

  const params = new URLSearchParams(window.location.search);
  const codeParam = params.get("code");
  if (codeParam) $("#join-code").value = codeParam.toUpperCase();

  // Quick-join modal
  $("#quick-join-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const errEl = $("#quick-join-error");
    errEl.textContent = "";
    const nickname = $("#quick-join-nickname").value.trim();
    if (!nickname) return;
    const code = $("#quick-join-code").dataset.code;
    const btn = e.submitter;
    btn.disabled = true;
    try {
      await ensureAuth();
      const { data, error } = await sb.rpc("join_room", { p_code: code, p_nickname: nickname });
      if (error) throw error;
      const row = data[0];
      state.nickname = nickname;
      state.roomId = row.room_id;
      state.playerId = row.player_id;
      saveSession();
      $("#quick-join-overlay").classList.add("hidden");
      await enterRoom();
    } catch (err) {
      console.error(err);
      errEl.textContent = err.message || "Couldn't join – check the link and try again.";
    } finally {
      btn.disabled = false;
    }
  });
}

function collectSettings() {
  const generations = $all('.gen-chip input:checked').map((i) => Number(i.value));
  return {
    generations: generations.length ? generations : [1],
    well_known_only: $("#well-known-toggle").checked,
    show_images: $("#show-images-toggle").checked,
    ai_difficulty: $('input[name="ai_difficulty"]:checked')?.value || "easy",
  };
}

async function handleCreateRoom(e) {
  e.preventDefault();
  const errEl = $("#create-error");
  errEl.textContent = "";
  const nickname = $("#create-nickname").value.trim();
  if (!nickname) {
    errEl.textContent = "Enter a nickname first.";
    return;
  }
  const mode = $('input[name="mode"]:checked').value;
  const settings = collectSettings();

  const btn = $("#create-room-btn");
  btn.disabled = true;
  try {
    await ensureAuth();
    const { data, error } = await sb.rpc("create_room", {
      p_nickname: nickname,
      p_mode: mode,
      p_settings: settings,
    });
    if (error) throw error;
    const row = data[0];
    state.nickname = nickname;
    state.roomId = row.room_id;
    state.playerId = row.player_id;
    saveSession();
    await enterRoom();
  } catch (err) {
    console.error(err);
    errEl.textContent = err.message || "Couldn't create the room.";
  } finally {
    btn.disabled = false;
  }
}

async function handleJoinRoom(e) {
  e.preventDefault();
  const errEl = $("#join-error");
  errEl.textContent = "";
  const nickname = $("#join-nickname").value.trim();
  const code = $("#join-code").value.trim().toUpperCase();
  if (!nickname || !code) {
    errEl.textContent = "Enter a nickname and room code.";
    return;
  }

  const btn = $("#join-room-btn");
  btn.disabled = true;
  try {
    await ensureAuth();
    const { data, error } = await sb.rpc("join_room", { p_code: code, p_nickname: nickname });
    if (error) throw error;
    const row = data[0];
    state.nickname = nickname;
    state.roomId = row.room_id;
    state.playerId = row.player_id;
    saveSession();
    await enterRoom();
  } catch (err) {
    console.error(err);
    errEl.textContent = err.message || "Couldn't join that room.";
  } finally {
    btn.disabled = false;
  }
}

// ============================================================================
// SHARED: fetching + realtime + routing between lobby/game
// ============================================================================

async function fetchRoom() {
  const { data, error } = await sb.from("rooms").select("*").eq("id", state.roomId).single();
  if (error) throw error;
  state.room = data;
}

async function fetchPlayers() {
  const { data, error } = await sb.from("players").select("*").eq("room_id", state.roomId);
  if (error) throw error;
  state.players = data || [];
  state.me = state.players.find((p) => p.id === state.playerId) || null;
}

async function fetchCards() {
  const { data, error } = await sb
    .from("cards")
    .select("*")
    .eq("room_id", state.roomId)
    .order("position", { ascending: true });
  if (error) throw error;
  state.cards = data || [];
}

async function fetchCardKeyIfSpymaster() {
  const isSpymaster = state.me?.role === "spymaster";
  const isFinished = state.room?.status === "finished";
  if (!isSpymaster && !isFinished) { state.cardKey = null; return; }
  const { data, error } = await sb.from("card_key").select("*").eq("room_id", state.roomId);
  if (error) { state.cardKey = null; return; }
  const map = {};
  (data || []).forEach((row) => (map[row.position] = row.colour));
  state.cardKey = map;
}

// A cheap fingerprint of everything that affects the display.
function computeStateSignature() {
  const r = state.room;
  const roomSig = r
    ? [
        r.status, r.mode, r.current_team, r.winner, r.guesses_remaining,
        r.clue_count, r.remaining_red, r.remaining_blue, JSON.stringify(r.current_clue),
        Array.isArray(r.clue_log) ? r.clue_log.length : 0,
        Array.isArray(r.guess_log) ? r.guess_log.length : 0,
      ].join("|")
    : "no-room";
  const playersSig = state.players
    .map((p) => `${p.id}:${p.team}:${p.role}:${p.nickname}`)
    .sort()
    .join(",");
  const cardsSig = state.cards
    .map((c) => `${c.position}:${c.revealed ? 1 : 0}:${c.revealed_colour || ""}`)
    .join(",");
  const keySig = state.cardKey ? "K" : "-";
  return [roomSig, playersSig, cardsSig, keySig].join("#");
}

let reconnectTimer = null;

function subscribeToRoom() {
  if (state.channel) {
    sb.removeChannel(state.channel);
    state.channel = null;
  }
  state.channel = sb
    .channel(`room-${state.roomId}`)
    .on(
      "postgres_changes",
      { event: "*", schema: "public", table: "rooms", filter: `id=eq.${state.roomId}` },
      async () => {
        await fetchRoom();
        await fetchCardKeyIfSpymaster();
        await render();
      }
    )
    .on(
      "postgres_changes",
      { event: "*", schema: "public", table: "players", filter: `room_id=eq.${state.roomId}` },
      async () => {
        await fetchPlayers();
        await fetchCardKeyIfSpymaster();
        await render();
      }
    )
    .on(
      "postgres_changes",
      { event: "*", schema: "public", table: "cards", filter: `room_id=eq.${state.roomId}` },
      async (payload) => {
        await fetchCards();
        await render(payload.new ? payload.new.position : null);
      }
    )
    .subscribe((status) => {
      if (status === "SUBSCRIBED") {
        if (reconnectTimer) {
          clearTimeout(reconnectTimer);
          reconnectTimer = null;
        }
        resyncRoom();
      } else if (status === "CHANNEL_ERROR" || status === "TIMED_OUT" || status === "CLOSED") {
        if (!reconnectTimer && state.roomId) {
          reconnectTimer = setTimeout(() => {
            reconnectTimer = null;
            subscribeToRoom();
          }, 2000);
        }
      }
    });
}

// Re-fetch everything and re-render. Used after our own actions (instant local
// feedback), on reconnect, on tab focus, and by the manual refresh.
async function resyncRoom(changedPosition) {
  if (!state.roomId) return;
  try {
    await fetchRoom();
    await fetchPlayers();
    await fetchCards();
    await fetchCardKeyIfSpymaster();
    await render(changedPosition);
  } catch (err) {
    console.error("Resync failed:", err);
  }
}

// Background safety net: every couple of seconds, quietly pull state and
// re-render only if something changed.
async function pollTick() {
  if (!state.roomId || document.hidden) return;
  try {
    await fetchRoom();
    await fetchPlayers();
    await fetchCards();
    await fetchCardKeyIfSpymaster();
    if (computeStateSignature() !== lastSignature) await render();
  } catch (err) {
    /* transient – next tick retries */
  }
}

async function enterRoom() {
  await fetchRoom();
  saveSession(); // update code in session map now that room is loaded
  await fetchPlayers();
  if (!state.me) {
    clearSession();
    showScreen("landing");
    return;
  }
  await fetchCards();
  await fetchCardKeyIfSpymaster();
  subscribeToRoom();
  setRoomPill(state.room.code);
  await render();
  if (isObserver()) {
    toast("All seats are taken – you've joined as an observer.");
  }
}

// ----------------------------------------------------------------------------
// Rendering – single entry point that routes to lobby or game
// ----------------------------------------------------------------------------
async function render(changedPosition) {
  if (!state.room) return;
  if (state.room.status !== "lobby" && state.cards.length === 0) {
    await fetchCards();
    await fetchCardKeyIfSpymaster();
  }
  renderInner(changedPosition);
  lastSignature = computeStateSignature();
}

function renderInner(changedPosition) {
  const room = state.room;
  if (!room) return;
  setRoomPill(room.code);

  if (room.status === "lobby") {
    renderLobby();
    showScreen("lobby");
    return;
  }
  renderGame(changedPosition);
  showScreen("game");
}

// ----------------------------------------------------------------------------
// Board rendering (shared by the lobby preview and the game)
// ----------------------------------------------------------------------------
function makeTile(card, { interactive, animatePositions }) {
  const tile = document.createElement("div");
  tile.className = "tile";
  const revealed = card.revealed;
  const peekColour = !revealed && state.cardKey ? state.cardKey[card.position] : null;

  if (revealed) {
    tile.classList.add("revealed");
    tile.dataset.colour = card.revealed_colour;
  } else if (peekColour) {
    tile.dataset.peek = peekColour;
  }

  const allowClick = interactive && canReveal() && !revealed;
  if (!revealed && !allowClick) tile.classList.add("locked");
  // Scan-sweep animation for newly revealed tiles. When several reveal at once
  // (e.g. the AI's turn) stagger them so they colour in one after another.
  const animIdx = animatePositions ? animatePositions.indexOf(card.position) : -1;
  if (revealed && animIdx >= 0) {
    tile.classList.add("scan-sweep");
    if (animIdx > 0) tile.style.setProperty("--sweep-delay", `${animIdx * 0.22}s`);
  }

  const peekLabel = { red: "R", blue: "B", neutral: "N", assassin: "A" };
  const badgeHtml = peekColour ? `<div class="peek-badge">${peekLabel[peekColour]}</div>` : "";

  // Reliable artwork via jsDelivr, with a fallback to the smaller default
  // sprite if the artwork PNG is ever missing, so tiles never stay blank.
  const artUrl = `${ART_BASE}/${card.pokemon_id}.png`;
  const fallbackUrl = `${SPRITE_BASE}/${card.pokemon_id}.png`;

  tile.innerHTML = `
    ${badgeHtml}
    <div class="tile-img-wrap"><img src="${artUrl}" alt="${escapeHtml(card.name)}" decoding="async" onerror="this.onerror=null;this.src='${fallbackUrl}'" /></div>
    <div class="tile-name">${escapeHtml(card.name)}</div>
  `;

  if (allowClick) tile.addEventListener("click", () => handleRevealCard(card.position));
  return tile;
}

// Keep every tile the same size but never truncate a Pokémon name: shrink a
// tile's label font ONLY when the full name won't fit on one line at the base
// size (longer all-gens names like "Walking Wake" step down a little; short
// names stay at the base size). Runs after layout so widths are real.
function _fitBoardNames(boardEl) {
  requestAnimationFrame(() => {
    boardEl.querySelectorAll(".tile-name").forEach((el) => {
      el.style.fontSize = ""; // reset to the CSS base each render
      if (!el.clientWidth) return; // not laid out (hidden) – skip
      let fs = parseFloat(getComputedStyle(el).fontSize) || 10;
      let guard = 32;
      while (el.scrollWidth > el.clientWidth && fs > 6 && guard-- > 0) {
        fs -= 0.5;
        el.style.fontSize = `${fs}px`;
      }
    });
  });
}

function renderBoardInto(el, opts) {
  const showImages = state.room?.settings?.show_images !== false;
  const clickable = opts.interactive && canReveal();
  const sig =
    state.cards
      .map((c) => {
        const peek = !c.revealed && state.cardKey ? state.cardKey[c.position] : "";
        return `${c.position}:${c.pokemon_id}:${c.revealed ? c.revealed_colour : "?"}:${peek}`;
      })
      .join(",") + `|${showImages ? "img" : "noimg"}|${clickable ? "click" : "lock"}`;

  // If nothing that affects the board has changed, leave the existing tiles
  // (and their already-loaded images) untouched instead of rebuilding.
  // Exception: always rebuild when there are tiles to animate so the
  // scan-sweep plays on each newly revealed tile.
  const hasAnim = opts.animatePositions && opts.animatePositions.length > 0;
  if (el.dataset.sig === sig && !hasAnim) return;
  el.dataset.sig = sig;

  el.innerHTML = "";
  el.classList.toggle("no-images", !showImages);
  state.cards.forEach((card) => el.appendChild(makeTile(card, opts)));
  if (showImages) _fitBoardNames(el);
}

// ============================================================================
// LOBBY SCREEN
// ============================================================================

function initLobbyScreen() {
  $("#leave-room-btn").addEventListener("click", () => {
    clearSession();
    showScreen("landing");
  });

  $("#copy-code-btn").addEventListener("click", async () => {
    const code = state.room?.code;
    if (!code) return;
    const url = `${window.location.origin}${window.location.pathname}?code=${code}`;
    try {
      await navigator.clipboard.writeText(url);
      toast("Invite link copied.");
    } catch {
      toast(`Room code: ${code}`);
    }
  });

  $("#start-game-btn").addEventListener("click", handleStartGame);
}

function seatButtonsHtml(team) {
  return `
    <div class="seat-btns">
      <button class="btn btn-ghost" data-action="claim" data-team="${team}" data-role="operative">Join as clue receiver</button>
      <button class="btn btn-ghost" data-action="claim" data-team="${team}" data-role="spymaster">Be clue giver</button>
    </div>`;
}

function renderTeamColumn(team) {
  const col = $(`#team-${team}-list`);
  const teamPlayers = state.players.filter((p) => p.team === team);
  const spymaster = teamPlayers.find((p) => p.role === "spymaster");
  const operatives = teamPlayers.filter((p) => p.role === "operative");

  let html = `<div class="role-slot">Clue giver</div>`;
  html += spymaster ? playerChipHtml(spymaster) : `<div class="empty-slot">Open seat</div>`;

  html += `<div class="role-slot">Clue receivers</div>`;
  html += operatives.length
    ? operatives.map(playerChipHtml).join("")
    : `<div class="empty-slot">No clue receivers yet</div>`;

  col.innerHTML = html;
}

function playerChipHtml(p) {
  const canRemove =
    state.me && state.me.is_host && state.room && state.room.status === "lobby" && p.team;
  const removeBtn = canRemove
    ? `<button class="remove-seat" data-remove="${p.id}" title="Remove from role">×</button>`
    : "";
  return `<div class="player-chip"><span>${escapeHtml(p.nickname)}</span><span class="chip-right">${
    p.is_host ? `<span class="host-badge">HOST</span>` : ""
  }${removeBtn}</span></div>`;
}

function renderLobby() {
  if (!state.room) return;
  const room = state.room;
  const is2p = isTwoPlayer(room);
  const isAi = isVsAI(room);
  const coop = is2p || isAi; // humans share the blue side, pick giver/receiver
  $("#lobby-room-code").textContent = room.code;

  // Mode instructions
  const info = $("#lobby-info");
  if (room.mode === "in_person") {
    info.classList.remove("hidden");
    info.innerHTML = `<strong>In-person mode.</strong> Share this screen so everyone can see the board. Each clue giver should join separately on their own phone using the room code, so they can privately see which Pokémon belong to their team. Everyone else can watch and call out guesses from this shared screen.`;
  } else if (isAi) {
    info.classList.remove("hidden");
    info.innerHTML = `<strong>Two-player vs AI (${escapeHtml(room.settings?.ai_difficulty || "easy")}).</strong> You're the blue team – one clue giver, one clue receiver. Claim clue giver to begin. After each of your turns the AI reveals some of its own red tiles, so race to clear all your blue Pokémon first – and never touch the assassin.`;
  } else if (is2p) {
    info.classList.remove("hidden");
    const modeLabel = isAsyncMode(room) ? "Turn-by-turn mode" : "Two-player mode";
    info.innerHTML = `<strong>${modeLabel}.</strong> One of you is the clue giver, the other the clue receiver. Claim clue giver to begin. Work together to reveal all of your team's Pokémon in as few rounds as possible – and never touch the assassin.`;
  } else {
    info.classList.add("hidden");
  }

  // Board preview (no colours unless you've claimed clue giver)
  renderBoardInto($("#lobby-board"), { interactive: false });

  // Team columns
  const redCol = $("#lobby-red-col");
  const blueCol = $("#lobby-blue-col");
  if (coop) {
    redCol.classList.add("hidden");
    blueCol.classList.remove("hidden");
    $("#lobby-blue-title").textContent = isAi ? "Your team (vs AI)" : "Players";
    renderTeamColumn("blue");
  } else {
    redCol.classList.remove("hidden");
    blueCol.classList.remove("hidden");
    $("#lobby-red-title").textContent = "Red team";
    $("#lobby-blue-title").textContent = "Blue team";
    renderTeamColumn("red");
    renderTeamColumn("blue");
  }

  // Seat picker
  const seatArea = $("#seat-picker");
  if (state.me && state.me.team) {
    const roleLabel = state.me.role === "spymaster" ? "clue giver" : "clue receiver";
    const teamLabel = coop ? "" : ` on <strong>${state.me.team}</strong>`;
    const waitNote = (coop && state.me.role === "operative")
      ? `You're set as <strong>clue receiver</strong>. Waiting for the clue giver to start and send the first clue.`
      : `You're set as <strong>${roleLabel}</strong>${teamLabel}. ${coop ? "" : "Waiting for the host to start."}`;
    seatArea.className = "";
    seatArea.innerHTML = `<div class="waiting-note">${waitNote}</div>`;
  } else if (coop) {
    seatArea.className = "";
    seatArea.innerHTML = `
      <div class="team-col">
        <div class="seat-btns">
          <button class="btn btn-ghost" data-action="claim" data-team="blue" data-role="spymaster">Be clue giver</button>
          <button class="btn btn-ghost" data-action="claim" data-team="blue" data-role="operative">Be clue receiver</button>
        </div>
      </div>`;
  } else {
    seatArea.className = "teams-grid";
    seatArea.innerHTML = `
      <div class="team-col team-red">${seatButtonsHtml("red")}</div>
      <div class="team-col team-blue">${seatButtonsHtml("blue")}</div>`;
  }

  $all('[data-action="claim"]', seatArea).forEach((btn) => {
    btn.addEventListener("click", () => handleClaimSeat(btn.dataset.team, btn.dataset.role));
  });

  // Host remove-seat controls (× on player chips)
  $all("[data-remove]").forEach((btn) => {
    btn.addEventListener("click", () => handleClearSeat(btn.dataset.remove));
  });

  // Host controls. Co-op / vs-AI modes auto-start when a clue giver is claimed,
  // so there's no manual "Start game" step – hide the panel entirely.
  const hostPanel = $("#host-panel");
  const isHost = state.me && state.me.is_host;
  hostPanel.classList.toggle("hidden", !isHost || coop);
  if (isHost && !coop) {
    const redReady = state.players.some((p) => p.team === "red" && p.role === "spymaster");
    const blueReady = state.players.some((p) => p.team === "blue" && p.role === "spymaster");
    const ready = redReady && blueReady;
    const hint = ready
      ? "Both teams have a clue giver – ready to start."
      : "Each team needs a clue giver before you can start.";
    $("#start-game-btn").disabled = !ready;
    $("#start-game-hint").textContent = hint;
  }
}

async function handleClaimSeat(team, role) {
  try {
    const { error } = await sb.rpc("claim_seat", {
      p_room_id: state.roomId,
      p_team: team,
      p_role: role,
    });
    if (error) throw error;
    await resyncRoom();
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't claim that seat.");
  }
}

async function handleClearSeat(targetPlayerId) {
  try {
    const { error } = await sb.rpc("clear_seat", {
      p_room_id: state.roomId,
      p_target_player_id: targetPlayerId,
    });
    if (error) throw error;
    await resyncRoom();
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't clear that seat.");
  }
}

async function handleStartGame() {
  const btn = $("#start-game-btn");
  btn.disabled = true;
  try {
    const { error } = await sb.rpc("start_game", { p_room_id: state.roomId });
    if (error) throw error;
    await resyncRoom();
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't start the game.");
    btn.disabled = false;
  }
}

// ============================================================================
// GAME SCREEN
// ============================================================================

function initGameScreen() {
  $("#clue-form").addEventListener("submit", handleSubmitClue);
  $("#clue-number").addEventListener("focus", function() { this.select(); });
  $("#end-turn-btn").addEventListener("click", handleEndTurn);
  $("#end-turn-btn-top").addEventListener("click", handleEndTurn);
  $("#leave-game-btn-top").addEventListener("click", () => { clearSession(); showScreen("landing"); });
  $("#share-clue-btn").addEventListener("click", () => handleShareClue());
  $("#share-board-btn").addEventListener("click", handleShareBoard);
  $("#leave-game-btn").addEventListener("click", () => {
    clearSession();
    showScreen("landing");
  });
  $("#new-game-btn").addEventListener("click", () => {
    clearSession();
    showScreen("landing");
  });
  $("#share-result-btn").addEventListener("click", handleShareResult);
  $("#see-board-btn").addEventListener("click", () => {
    dismissWin(state.roomId); // remember this choice so the overlay stays closed
    $("#win-overlay").classList.add("hidden");
  });
}

function isTwoPlayer(room) {
  return room?.mode === "two_player" || room?.mode === "turn_by_turn";
}

function isAsyncMode(room) {
  return room?.mode === "turn_by_turn";
}

function isVsAI(room) {
  return room?.mode === "two_player_ai";
}

// Any mode where two humans share the blue side and pick clue-giver / receiver
// (co-op two-player, turn-by-turn, or vs-AI).
function isBlueTeamMode(room) {
  return isTwoPlayer(room) || isVsAI(room);
}

function isObserver() {
  return !!(state.me && !state.me.team && !state.me.role && state.room?.status === "in_progress");
}

function canReveal() {
  const room = state.room;
  const me = state.me;
  if (!room || !me) return false;
  if (room.status !== "in_progress" || !room.current_clue) return false;
  if (room.mode === "in_person") return me.is_host || me.team === room.current_team;
  if (isVsAI(room)) return me.role === "operative" && room.current_team === "blue";
  if (isTwoPlayer(room)) return me.role === "operative";
  return me.team === room.current_team && me.role === "operative";
}

function canPass() {
  const room = state.room;
  const me = state.me;
  if (!room || !me) return false;
  if (room.status !== "in_progress" || !room.current_clue) return false;
  if (room.mode === "in_person") return me.is_host || me.team === room.current_team;
  if (isVsAI(room)) return me.role === "operative" && room.current_team === "blue";
  if (isTwoPlayer(room)) return me.role === "operative";
  return me.team === room.current_team && me.role === "operative";
}

function canGiveClue() {
  const room = state.room;
  const me = state.me;
  if (!room || !me) return false;
  if (room.status !== "in_progress" || room.current_clue) return false;
  if (isVsAI(room)) return me.role === "spymaster" && room.current_team === "blue";
  if (isTwoPlayer(room)) return me.role === "spymaster";
  return me.role === "spymaster" && me.team === room.current_team;
}

function renderGame(changedPosition) {
  const room = state.room;
  if (!room) return;
  const is2p = isTwoPlayer(room);
  const isAsync = isAsyncMode(room);
  const isAi = isVsAI(room);
  const coop = is2p || isAi; // two humans share the blue side
  // vs-AI: current_team === 'red' means the AI's turn is pending (waiting for the
  // client to trigger its reveal after a short "thinking" pause).
  const aiThinking = isAi && room.status === "in_progress" && room.current_team === "red";

  // --- Detect newly revealed tiles for animation + sound effects -----------
  const revealedNow = new Set(state.cards.filter((c) => c.revealed).map((c) => c.position));
  let newlyRevealed = [];
  if (state.revealedSnapshot === null) {
    state.revealedSnapshot = revealedNow; // first render for this room – seed, don't animate
  } else {
    newlyRevealed = [...revealedNow].filter((p) => !state.revealedSnapshot.has(p));
    // Put the tile the local player just clicked first so it animates before AI tiles.
    if (changedPosition != null && newlyRevealed.includes(changedPosition)) {
      newlyRevealed = [changedPosition, ...newlyRevealed.filter((p) => p !== changedPosition)];
    }
    state.revealedSnapshot = revealedNow;
  }

  // Sound: reveal outcomes
  if (newlyRevealed.length) {
    const byPos = Object.fromEntries(state.cards.map((c) => [c.position, c]));
    const cols = newlyRevealed.map((p) => byPos[p]?.revealed_colour);
    const myTeam = coop ? "blue" : (state.me?.team || room.current_team);
    if (cols.includes("assassin")) playSound("assassin");
    else if (isAi) {
      if (cols.includes("neutral")) playSound("wrong");
      else if (cols.includes("red")) playSound("ai");
      else if (cols.includes("blue")) playSound("correct");
    } else if (cols.some((c) => c && c !== myTeam)) playSound("wrong");
    else if (cols.some((c) => c === myTeam)) playSound("correct");
  }

  // Sound: a new clue was submitted
  const cc = room.clue_count ?? 0;
  if (state._prevClueCount != null && cc > state._prevClueCount) playSound("clue");
  state._prevClueCount = cc;

  // Sound: game just ended
  if (state._prevStatus && state._prevStatus !== "finished" && room.status === "finished") {
    if (room.winner === null) { /* assassin sound already played on the reveal */ }
    else if (isAi) playSound(room.winner === "blue" ? "win" : "lose");
    else playSound("win");
  }
  state._prevStatus = room.status;

  // Detect turn ending (clue cleared) to auto-share in async mode
  const prevClue = state._prevClue;
  state._prevClue = room.current_clue ?? null;
  if (prevClue && !room.current_clue && isAsync && state.me?.role === "operative" && room.status === "in_progress") {
    handleShareBoard();
  }

  // Turn banner
  const banner = $("#turn-banner");
  banner.classList.remove("team-red", "team-blue");
  if (room.status === "in_progress") {
    banner.classList.add(`team-${room.current_team}`);
    $("#turn-team-value").textContent = coop
      ? room.current_clue ? "GUESSING" : "CLUE GIVER'S TURN"
      : `${room.current_team.toUpperCase()} TEAM'S TURN`;
  } else {
    $("#turn-team-value").textContent = room.status === "finished" ? "Game over" : "–";
  }

  // vs-AI: show the AI's turn and, once, trigger its reveal after a short pause
  // so the AI feels deliberate. Only the clue receiver's client triggers it.
  if (aiThinking) {
    $("#turn-team-value").textContent = "🤖 AI'S TURN";
    if (state.me?.role === "operative" && !aiTurnTimer) {
      aiTurnTimer = setTimeout(async () => {
        aiTurnTimer = null;
        try {
          const { error } = await sb.rpc("ai_take_turn", { p_room_id: state.roomId });
          if (error) throw error;
          await resyncRoom();
        } catch (err) { console.error(err); }
      }, 2500);
    }
  } else if (aiTurnTimer) {
    clearTimeout(aiTurnTimer);
    aiTurnTimer = null;
  }

  // Timer
  renderTimer();

  // Clue readout (word + number)
  const clueReadout = $("#clue-readout");
  if (room.current_clue) {
    clueReadout.classList.remove("hidden");
    $("#clue-word-value").textContent = `${room.current_clue.word}, ${room.current_clue.number}`;
    const guessesLeft = room.guesses_remaining >= 99 ? "∞" : room.guesses_remaining;
    $("#clue-count-value").textContent = `${guessesLeft} guess${room.guesses_remaining === 1 ? "" : "es"} left`;
    // Snapshot which tiles are already revealed when this clue first appears,
    // so we can tell the operative what they guessed when they share the board.
    const clueId = `${room.current_clue.word}:${room.current_clue.number}:${room.clue_count}`;
    if (state.lastClueWord !== clueId) {
      state.lastClueWord = clueId;
      state.turnStartRevealed = new Set(state.cards.filter((c) => c.revealed).map((c) => c.position));
    }
  } else {
    clueReadout.classList.add("hidden");
  }

  // Observer / spy banners (mutually exclusive)
  const spyBanner = $("#spy-banner");
  const observerBanner = $("#observer-banner");
  const isGiver = state.me && state.me.role === "spymaster";
  const observer = isObserver();
  spyBanner.classList.add("hidden"); // removed – not useful to display
  observerBanner.classList.toggle("hidden", !observer);
  const legend = $("#board-legend");
  legend.classList.toggle("hidden", !isGiver);
  $("#legend-red").classList.toggle("hidden", is2p); // co-op two-player has no red team (vs-AI does)

  // Clue form
  $("#clue-form").classList.toggle("hidden", !canGiveClue());

  // Waiting-for-clue line
  const waiting = $("#waiting-for-clue");
  if (aiThinking) {
    waiting.classList.remove("hidden");
    waiting.textContent = "🤖 The AI is choosing its tiles…";
  } else if (room.status === "in_progress" && !room.current_clue && !canGiveClue()) {
    waiting.classList.remove("hidden");
    waiting.textContent = coop
      ? "Waiting for the clue giver's clue..."
      : `Waiting for the ${room.current_team} clue giver's clue...`;
  } else {
    waiting.classList.add("hidden");
  }

  // End turn buttons (top + bottom)
  $("#end-turn-btn").classList.toggle("hidden", !canPass());
  $("#end-turn-btn-top").classList.toggle("hidden", !canPass());

  // Share clue – only for the clue giver, and only while a clue is active
  const isSpymaster = state.me?.role === "spymaster";
  const hasClue = room.status === "in_progress" && !!room.current_clue;
  $("#share-clue-row").classList.toggle("hidden", !(isSpymaster && hasClue));

  // Share board – for operatives between turns; and for everyone once the game
  // is over (so the final board + summary can be shared).
  const isOperative = state.me?.role === "operative";
  const betweenTurns = room.status === "in_progress" && !room.current_clue;
  const finished = room.status === "finished";
  const shareBtn = $("#share-board-btn");
  if (shareBtn) shareBtn.textContent = finished ? "↗ Share result" : "↗ Share board";
  $("#share-board-row").classList.toggle("hidden", !((isOperative && betweenTurns) || finished));

  // Board
  renderBoardInto($("#board"), { interactive: true, animatePositions: newlyRevealed });

  // In-game team roster (always visible so players know who's who)
  renderGameTeams(room);

  // Clue log
  renderClueLog(room);

  // How-to-play banner
  renderModeExplainer(room);

  // Counts / rounds
  const redLeft = countRemaining(room, "red");
  const blueLeft = countRemaining(room, "blue");
  if (is2p) {
    $("#count-red-wrap").classList.add("hidden");
    $("#count-blue-wrap").classList.remove("hidden");
    $("#count-blue").textContent = blueLeft === null ? "–" : blueLeft;
    $("#round-wrap").classList.remove("hidden");
    $("#round-count").textContent = room.clue_count ?? 0;
  } else {
    $("#count-red-wrap").classList.remove("hidden");
    $("#count-blue-wrap").classList.remove("hidden");
    $("#round-wrap").classList.add("hidden");
    $("#count-red").textContent = redLeft === null ? "–" : redLeft;
    $("#count-blue").textContent = blueLeft === null ? "–" : blueLeft;
  }

  // Win / lose overlay – but respect a prior "See the board" dismissal so the
  // overlay doesn't pop back up when the player returns to the tab/app.
  const winOverlay = $("#win-overlay");
  if (room.status === "finished" && !isWinDismissed(state.roomId)) {
    winOverlay.classList.remove("hidden");
    const card = $("#win-card");
    card.classList.remove("win-red", "win-blue");
    if (isAi) {
      if (room.winner === "blue") {
        card.classList.add("win-blue");
        $("#win-title").textContent = `You beat the AI in ${room.clue_count} round${room.clue_count === 1 ? "" : "s"}!`;
        $("#win-subtitle").textContent = "Great teamwork – you cleared your Pokémon first.";
      } else if (room.winner === "red") {
        card.classList.add("win-red");
        $("#win-title").textContent = "The AI won!";
        $("#win-subtitle").textContent = "The AI cleared its tiles first – try an easier setting or a sharper clue.";
      } else {
        $("#win-title").textContent = "You hit the assassin!";
        $("#win-subtitle").textContent = "The assassin got you – better luck next time.";
      }
    } else if (is2p) {
      if (room.winner === "blue") {
        card.classList.add("win-blue");
        $("#win-title").textContent = `Cleared in ${room.clue_count} round${
          room.clue_count === 1 ? "" : "s"
        }!`;
        if (!statsRequested) {
          $("#win-subtitle").textContent = twoPlayerMessage(room.clue_count);
          fetchTwoPlayerStats(room.clue_count);
        }
      } else {
        $("#win-title").textContent = "You hit the assassin!";
        $("#win-subtitle").textContent = "The assassin got you – better luck next time.";
      }
    } else {
      card.classList.add(`win-${room.winner}`);
      $("#win-title").textContent = `${(room.winner || "").toUpperCase()} TEAM WINS`;
      $("#win-subtitle").textContent = "";
    }
  } else {
    winOverlay.classList.add("hidden");
  }
}

function countRemaining(room, team) {
  if (!room.starting_team) return null;
  const total = team === room.starting_team ? 9 : 8;
  const revealed = state.cards.filter((c) => c.revealed && c.revealed_colour === team).length;
  return total - revealed;
}

// ----------------------------------------------------------------------------
// Timer
// ----------------------------------------------------------------------------
function formatDuration(ms, long = false) {
  const s = Math.max(0, Math.floor(ms / 1000));
  if (!long) {
    const m = Math.floor(s / 60);
    return `${m}:${String(s % 60).padStart(2, "0")}`;
  }
  const d = Math.floor(s / 86400);
  const h = Math.floor((s % 86400) / 3600);
  const m = Math.floor((s % 3600) / 60);
  const ss = s % 60;
  const parts = [];
  if (d) parts.push(`${d}d`);
  if (h || d) parts.push(`${h}h`);
  if (m || h || d) parts.push(`${m}m`);
  parts.push(`${ss}s`);
  return parts.join(" ");
}

function renderTimer() {
  const el = $("#turn-timer");
  const room = state.room;
  if (!el || !room) return;

  const isAsync = isAsyncMode(room);
  const coop = isTwoPlayer(room) || isVsAI(room); // elapsed-time modes (timer starts on first clue)

  if (room.status === "in_progress") {
    if (coop) {
      // started_at is stamped on the first clue, so the timer only runs once
      // the game is actually underway.
      if (!room.started_at) { el.textContent = "Time elapsed: 0:00"; return; }
      const start = new Date(room.started_at).getTime();
      el.textContent = `Time elapsed: ${formatDuration(serverNow() - start, isAsync)}`;
    } else {
      // Classic per-turn timer. turn_started_at is stamped when the clue is
      // submitted, so during the clue giver's thinking phase it's null – anchor
      // to when we first saw this clue-giving turn so the timer keeps running
      // instead of sitting at 0:00.
      let start;
      if (room.turn_started_at) {
        start = new Date(room.turn_started_at).getTime();
      } else {
        const key = `${room.current_team}:${room.clue_count || 0}`;
        if (!state._cluePhase || state._cluePhase.key !== key) {
          state._cluePhase = { key, at: serverNow() };
        }
        start = state._cluePhase.at;
      }
      el.textContent = `This turn: ${formatDuration(serverNow() - start)}`;
    }
  } else if (room.status === "finished" && coop) {
    const start = room.started_at ? new Date(room.started_at).getTime() : 0;
    const end = room.finished_at ? new Date(room.finished_at).getTime() : serverNow();
    el.textContent = start ? `Total time: ${formatDuration(end - start, isAsync)}` : "";
  } else {
    el.textContent = "";
  }
}

// ----------------------------------------------------------------------------
// In-game team roster
// ----------------------------------------------------------------------------
function renderGameTeams(room) {
  const el = $("#game-teams");
  const is2p = isTwoPlayer(room);
  const isAi = isVsAI(room);

  const playerRow = (p) => {
    const roleLabel = p.role === "spymaster" ? "clue giver" : p.role === "operative" ? "receiver" : "";
    const meTag = p.id === state.playerId ? " (you)" : "";
    return `<div class="gt-player"><span>${escapeHtml(p.nickname)}${escapeHtml(meTag)}</span>${
      roleLabel ? `<span class="gt-role">${roleLabel}</span>` : ""
    }</div>`;
  };

  const observers = state.players.filter((p) => !p.team && !p.role);
  const observersHtml = observers.length
    ? `<div class="gt-col gt-observers"><div class="gt-title">Observers</div>${observers.map(playerRow).join("")}</div>`
    : "";

  if (isAi) {
    // Humans are blue; the opponent is the AI (red).
    const blue = state.players.filter((p) => p.team === "blue");
    el.classList.remove("hidden");
    el.innerHTML = `
      <div class="gt-col gt-blue"><div class="gt-title">Your team</div>${blue.length ? blue.map(playerRow).join("") : '<div class="gt-player" style="color:var(--text-faint)">–</div>'}</div>
      <div class="gt-col gt-red"><div class="gt-title">AI opponent</div><div class="gt-player"><span>🤖 Computer</span><span class="gt-role">${escapeHtml(room.settings?.ai_difficulty || "easy")}</span></div></div>
      ${observersHtml}`;
  } else if (is2p) {
    const bluePlayers = state.players.filter((p) => p.team === "blue");
    if (bluePlayers.length === 0 && observers.length === 0) { el.classList.add("hidden"); return; }
    el.classList.remove("hidden");
    el.innerHTML = `<div class="gt-col gt-single"><div class="gt-title">Players</div>${bluePlayers.map(playerRow).join("")}</div>${observersHtml}`;
  } else {
    const red = state.players.filter((p) => p.team === "red");
    const blue = state.players.filter((p) => p.team === "blue");
    if (red.length === 0 && blue.length === 0 && observers.length === 0) { el.classList.add("hidden"); return; }
    el.classList.remove("hidden");
    el.innerHTML = `
      <div class="gt-col gt-red"><div class="gt-title">Red team</div>${red.length ? red.map(playerRow).join("") : '<div class="gt-player" style="color:var(--text-faint)">–</div>'}</div>
      <div class="gt-col gt-blue"><div class="gt-title">Blue team</div>${blue.length ? blue.map(playerRow).join("") : '<div class="gt-player" style="color:var(--text-faint)">–</div>'}</div>
      ${observersHtml}`;
  }
}

// ----------------------------------------------------------------------------
// How-to-play banner – a short reminder of the mode's dynamic, under the log
// ----------------------------------------------------------------------------
const MODE_EXPLAINERS = {
  online: "<strong>Classic online.</strong> Two teams race to find their own Pokémon. Each team's clue giver gives a one-word clue and a number; guessers tap tiles – find your team's, avoid the other team's, the neutrals, and never the assassin.",
  in_person: "<strong>In person.</strong> This screen shows the board for everyone. Each team's clue giver peeks at the key privately on their own phone and gives one-word clues; the group guesses on this shared screen.",
  two_player: "<strong>Two-player co-op.</strong> Work together to reveal all 9 of your blue Pokémon in as few rounds as possible. One gives clues, the other guesses. Hit the assassin and it's game over.",
  turn_by_turn: "<strong>Turn-by-turn co-op.</strong> Same as two-player, played at your own pace: the clue giver sends a clue, then shares the link so the guesser can take their turn whenever they like.",
  two_player_ai: "<strong>Two-player vs AI.</strong> You're the blue team – clear all 9 of your blue Pokémon before the AI reveals all 8 of its red ones. After each of your turns the AI flips over some red tiles. Avoid the assassin!",
};

function renderModeExplainer(room) {
  const el = $("#mode-explainer");
  if (!el) return;
  const text = MODE_EXPLAINERS[room.mode];
  if (!text) { el.classList.add("hidden"); return; }
  el.classList.remove("hidden");
  el.innerHTML = text;
}

// ----------------------------------------------------------------------------
// Clue log
// ----------------------------------------------------------------------------
function renderClueLog(room) {
  const panel = $("#clue-log");
  const list = $("#clue-log-list");
  const clueLog = Array.isArray(room.clue_log) ? room.clue_log : [];
  const guessLog = Array.isArray(room.guess_log) ? room.guess_log : [];
  if (clueLog.length === 0) {
    panel.classList.add("hidden");
    return;
  }
  panel.classList.remove("hidden");
  const is2p = isTwoPlayer(room);
  list.innerHTML = clueLog
    .map((c, i) => {
      let headerHtml;
      if (is2p) {
        headerHtml = `<div class="clue-log-row"><span class="cl-turn">Turn ${i + 1}</span><span class="cl-word">${escapeHtml(c.word)}</span><span class="cl-num">× ${c.number}</span></div>`;
      } else {
        const teamClass = c.team === "red" ? "cl-red" : "cl-blue";
        headerHtml = `<div class="clue-log-row"><span class="cl-dot ${teamClass}"></span><span class="cl-word">${escapeHtml(c.word)}</span><span class="cl-num">× ${c.number}</span></div>`;
      }
      const guesses = guessLog.filter((g) => g.clue_index === i);
      const guessesHtml = guesses
        .map((g) => {
          if (g.ai) {
            // The AI revealing one of its own red tiles on its turn.
            return `<div class="clue-log-row clue-guess"><span class="cl-ai">🤖</span><span class="cl-guess-name">${escapeHtml(g.name)}</span><span class="cl-colour-red">red</span></div>`;
          }
          const iconClass = g.correct ? "cl-correct" : "cl-wrong";
          const icon = g.correct ? "✓" : "✗";
          return `<div class="clue-log-row clue-guess"><span class="${iconClass}">${icon}</span><span class="cl-guess-name">${escapeHtml(g.name)}</span><span class="cl-colour-${g.colour}">${g.colour}</span></div>`;
        })
        .join("");
      return headerHtml + guessesHtml;
    })
    .join("");
}

// ----------------------------------------------------------------------------
// Two-player result messages + stats
// ----------------------------------------------------------------------------
function twoPlayerMessage(turns) {
  if (turns <= 1) return "*Pikachu surprised face*";
  if (turns === 2) return "Okay... that's ridiculous! You've played this game too much";
  if (turns === 3) return "Amazing! How did you manage that!?";
  if (turns === 4) return "Wow! Now that's some impressive team chemistry!";
  if (turns === 5) return "Nice play! That's a solid score";
  if (turns === 6) return "Okay, that's not too bad";
  return "You can do better than that.";
}

async function fetchTwoPlayerStats() {
  if (statsRequested) return;
  statsRequested = true;
  try {
    const { data, error } = await sb.rpc("record_two_player_result", { p_room_id: state.roomId });
    if (error) throw error;
    const row = data[0];
    const msg = twoPlayerMessage(row.your_turns);
    const statLine =
      row.total_games > 1
        ? `<br>You finished faster than ${row.faster_pct}% of players.`
        : `<br>You're the first to finish – a record to beat!`;
    $("#win-subtitle").innerHTML = `${escapeHtml(msg)}${statLine}`;
  } catch (err) {
    console.error(err);
  }
}

// ----------------------------------------------------------------------------
// Share helpers
// ----------------------------------------------------------------------------
function roomUrl() {
  const code = state.room?.code;
  if (!code) return window.location.href;
  const url = new URL(window.location.href);
  url.search = "";
  url.hash = "";
  url.searchParams.set("code", code);
  return url.toString();
}

async function nativeShare(payload) {
  if (navigator.share) {
    try { await navigator.share(payload); return; } catch (_) { /* user cancelled or not supported */ }
  }
  // Fallback: copy text to clipboard
  const text = [payload.title, payload.text, payload.url].filter(Boolean).join("\n");
  await navigator.clipboard.writeText(text);
  toast("Copied to clipboard!");
}

async function handleShareClue(word, number) {
  const clue = word != null ? { word, number } : state.room?.current_clue;
  if (!clue) return;
  const url = roomUrl();
  const text = `Clue: ${clue.word} × ${clue.number}\nIt's your turn to guess!`;
  await nativeShare({ title: "Pokémon Codenames", text, url });
}

function buildEmojiGrid() {
  const EMOJI = { red: "🟥", blue: "🟦", neutral: "🟨", assassin: "⬛", unrevealed: "⬜" };
  const sorted = [...state.cards].sort((a, b) => a.position - b.position);
  const rows = [];
  for (let r = 0; r < 5; r++) {
    rows.push(sorted.slice(r * 5, r * 5 + 5).map((c) => c.revealed ? (EMOJI[c.revealed_colour] ?? EMOJI.neutral) : EMOJI.unrevealed).join(""));
  }
  return rows.join("\n");
}

// Full end-of-game recap: final grid + every clue with its guesses (✅/❌),
// plus the outcome headline.
function buildResultShareText() {
  const room = state.room;
  const grid = buildEmojiGrid();
  const clueLog = Array.isArray(room.clue_log) ? room.clue_log : [];
  const guessLog = Array.isArray(room.guess_log) ? room.guess_log : [];

  let outcome;
  if (isVsAI(room)) {
    outcome = room.winner === "blue" ? `Beat the AI (${room.settings?.ai_difficulty || "easy"}) in ${room.clue_count} rounds!`
            : room.winner === "red" ? `Lost to the AI (${room.settings?.ai_difficulty || "easy"}).`
            : `Hit the assassin! 💀`;
  } else if (isTwoPlayer(room)) {
    outcome = room.winner === "blue" ? `Cleared the board in ${room.clue_count} rounds!` : `Hit the assassin! 💀`;
  } else {
    outcome = `${(room.winner || "").toUpperCase()} team wins!`;
  }

  const lines = [`Pokémon Codenames`, outcome, grid, ""];
  clueLog.forEach((c, i) => {
    lines.push(`${i + 1}. "${c.word}" ×${c.number}`);
    guessLog.filter((g) => g.clue_index === i).forEach((g) => {
      // AI guesses get the same robot marker used on the board / clue log.
      const who = g.ai ? "🤖 " : "";
      lines.push(`   ${g.correct ? "✅" : "❌"} ${who}${g.name}`);
    });
  });
  return lines.join("\n");
}

async function handleShareResult() {
  await nativeShare({
    title: "Pokémon Codenames – result",
    text: buildResultShareText(),
    url: roomUrl(),
  });
}

async function handleShareBoard() {
  // Once the game is finished, "Share board" becomes a full result recap.
  if (state.room?.status === "finished") return handleShareResult();

  const url = roomUrl();
  const room = state.room;
  const is2p = isTwoPlayer(room) || isVsAI(room);
  const myTeam = is2p ? "blue" : state.me?.team;

  // Work out what was guessed this turn using the snapshot taken when the clue arrived
  const thisRoundCards = state.cards.filter((c) => c.revealed && !state.turnStartRevealed.has(c.position));
  const correct = thisRoundCards.filter((c) => c.revealed_colour === myTeam).length;
  const wrong = thisRoundCards.filter((c) => c.revealed_colour !== myTeam).length;

  // Remaining team tiles – computed from the revealed cards so it's accurate.
  const remaining = countRemaining(room, is2p ? "blue" : myTeam);

  const grid = buildEmojiGrid();

  const turnSummary = [];
  if (correct > 0) turnSummary.push(`${correct} correct`);
  if (wrong > 0) turnSummary.push(`${wrong} wrong`);
  const turnLine = turnSummary.length ? `This turn: ${turnSummary.join(", ")}` : "";
  const teamColour = is2p ? "blue" : myTeam;
  const remainLine = remaining != null ? `${remaining} ${teamColour} tile${remaining === 1 ? "" : "s"} left to find` : "";

  const text = [
    `Pokémon Codenames`,
    grid,
    [turnLine, remainLine].filter(Boolean).join(" · "),
    `Your turn:`,
  ].filter(Boolean).join("\n");

  await nativeShare({ title: "Pokémon Codenames – board update", text, url });
}

// ----------------------------------------------------------------------------
// Game actions
// ----------------------------------------------------------------------------
function clueOverlapsPokemon(clue) {
  const norm = (s) => s.toLowerCase().replace(/[^a-z]/g, "");
  const clueNorm = norm(clue);
  if (!clueNorm) return null;
  for (const card of (state.cards || [])) {
    const name = norm(card.name);
    if (!name) continue;
    if ((name.includes(clueNorm) && clueNorm.length > 3) || (clueNorm.includes(name) && name.length > 3)) return card.name;
  }
  return null;
}

async function handleSubmitClue(e) {
  e.preventDefault();
  const word = $("#clue-word").value.trim();
  const number = Number($("#clue-number").value);
  if (!word) return;
  const overlap = clueOverlapsPokemon(word);
  if (overlap) {
    toast(`"${word}" overlaps with "${overlap}" on the board. Pick a different clue.`);
    return;
  }
  const btn = $("#submit-clue-btn");
  btn.disabled = true;
  try {
    const { error } = await sb.rpc("submit_clue", {
      p_room_id: state.roomId,
      p_word: word,
      p_number: number,
    });
    if (error) throw error;
    await resyncRoom();
    if (isAsyncMode(state.room) || isVsAI(state.room)) await handleShareClue(word, number);
    $("#clue-word").value = "";
    $("#clue-number").value = "1";
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't submit that clue.");
  } finally {
    btn.disabled = false;
  }
}

let _revealInProgress = false;
async function handleRevealCard(position) {
  if (_revealInProgress) return;
  _revealInProgress = true;
  const hadClue = !!state.room?.current_clue;
  try {
    const { error } = await sb.rpc("reveal_card", { p_room_id: state.roomId, p_position: position });
    if (error) throw error;
    await resyncRoom(position);
    // vs-AI: if that guess ended the turn, auto-open the board share for the
    // clue receiver (matches the pass-to-share behaviour of turn-by-turn).
    if (isVsAI(state.room) && state.me?.role === "operative" && hadClue && !state.room?.current_clue) {
      await handleShareBoard();
    }
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't reveal that tile.");
  } finally {
    _revealInProgress = false;
  }
}

async function handleEndTurn() {
  try {
    const { error } = await sb.rpc("end_turn", { p_room_id: state.roomId });
    if (error) throw error;
    await resyncRoom();
    if (isAsyncMode(state.room) || isVsAI(state.room)) await handleShareBoard();
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't pass the turn.");
  }
}

// ----------------------------------------------------------------------------
// Utilities
// ----------------------------------------------------------------------------
function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str ?? "";
  return div.innerHTML;
}

// ============================================================================
// DAILY PUZZLE (1 player)
// ============================================================================
const daily = {
  pool: null, date: null, tiles: [], clues: [], revealedHints: [],
  revealed: {}, // position -> colour
  bluesFound: 0, bluesTotal: 9, mistakes: 0, maxMistakes: 5, hintsUsed: 0,
  shownHintIdx: [], noMoreHints: false,
  startedAt: null, finished: false, outcome: null, solution: null, solutionClues: null,
  taps: [], attemptId: null, rating: null,
  // Timer as an accumulator of ACTIVE time so it can pause when the player
  // leaves the tab/app: elapsedMs = banked active time; runningSince = when the
  // current active stretch began (null while paused/finished); timerOn = started.
  elapsedMs: 0, runningSince: null, timerOn: false,
  // Offline play: `sealed` is the obfuscated blob from the server; `key` is the
  // unsealed { c: {pos->colour}, h: hints[], k: clues[] }. When `key` is set,
  // every reveal / hint / finish is resolved locally with no further network,
  // so a dropped connection after load doesn't stop the puzzle.
  sealed: null, key: null,
  // Player's own scratch notes (per device, never sent anywhere): `clueDone`
  // is a set of clue ids the player greyed out; `clueLeft` maps a clue id to how
  // many of its tiles the player thinks are still to find (0..number); `notes`
  // maps a tile position to an array of clue indices (colours) pencilled on it.
  clueDone: {}, clueLeft: {}, notes: {},
  // Tutorial "test game": a self-contained example board played fully offline.
  // Nothing is saved, logged or shareable; finishing offers today's real puzzles.
  practice: false,
  // QA / playtest mode (URL-gated ?qa=1): play upcoming boards back-to-back and
  // save a rating + note per board to the daily_feedback table. Like practice,
  // nothing is cached to localStorage and no player attempt is logged. `qaQueue`
  // and `qaIndex` persist across boards (not cleared by _dailyReset).
  qa: false, qaQueue: [], qaIndex: 0,
};

// One vivid colour per base clue, by display order. Used both to tint the clue
// chips and as the pencil-marking palette on tiles (Clues-by-Sam style).
const DAILY_CLUE_COLORS = ["#e5484d", "#f5a524", "#46c26a", "#3fb6e0", "#c150c8"];

// Un-seal the offline puzzle blob (mirror of _daily_seal in SQL): base64-decode,
// XOR with the shared key, then parse. Kept deliberately lightweight – this is
// obfuscation so the answers aren't readable at a glance, not real encryption.
const DAILY_SEAL_KEY = [142, 55, 91, 44, 116, 17, 163];
function _dailyUnseal(b64) {
  const bin = atob(String(b64).replace(/\s+/g, "")); // Postgres base64 wraps at 76 cols

  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i) ^ DAILY_SEAL_KEY[i % 7];
  return JSON.parse(new TextDecoder().decode(out));
}
// A stable signature of a board (tile names + clue words). If the puzzle for a
// date/pool is re-authored (e.g. a mid-day difficulty change), the signature
// changes, so a cached "completed"/in-progress record for the OLD board is
// ignored and the player can attempt the new one.
function _dailySig(tiles, clues) {
  const t = (tiles || []).map((x) => x.name).sort().join("|");
  const c = (clues || []).map((x) => x.word).sort().join("|");
  const s = t + "#" + c;
  let h = 5381;
  for (let i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) >>> 0;
  return h.toString(36);
}
// Base clues for mid-game display, with the answer-bearing fields removed.
function _dailyStripClues(clues) {
  return (clues || []).map((c) => {
    const o = { word: c.word, number: c.number, cat: c.cat };
    if (c.anti) o.anti = true;
    return o;
  });
}
// The next most-helpful unshown hint, computed locally (mirror of
// daily_hint_next): prefer the hint covering the most STILL-unrevealed blues,
// tie-break easier category first, then order.
function _dailyNextHintLocal() {
  const revealed = Object.keys(daily.revealed).map(Number);
  const hints = (daily.key && daily.key.h) || [];
  let best = null;
  hints.forEach((hint, idx) => {
    if (daily.shownHintIdx.includes(idx)) return;
    const t = hint.t || [];
    const unrev = t.filter((p) => !revealed.includes(p)).length;
    if (unrev <= 0) return;
    const cat = hint.cat || 1;
    if (!best || unrev > best.unrev || (unrev === best.unrev && cat < best.cat)) {
      best = { idx, unrev, cat, hint };
    }
  });
  if (!best) return null;
  return { word: best.hint.word, number: best.hint.number, cat: best.hint.cat || 1, idx: best.idx };
}
// Find a saved-but-still-current daily for this pool (used to resume offline if
// the initial fetch fails). Returns the parsed record, or null.
function _latestSavedForPool(pool) {
  try {
    for (let i = 0; i < localStorage.length; i++) {
      const k = localStorage.key(i);
      if (k && k.startsWith(DAILY_KEY_PREFIX) && k.endsWith(":" + pool)) {
        const s = JSON.parse(localStorage.getItem(k));
        if (s && s.pool === pool && s.sealed) return s;
      }
    }
  } catch {}
  return null;
}

// Active elapsed time (ms/secs), counting only while the timer is running.
function dailyElapsedMs() {
  return daily.elapsedMs + (daily.runningSince && !daily.finished ? Date.now() - daily.runningSince : 0);
}
function dailyElapsedSecs() { return Math.floor(dailyElapsedMs() / 1000); }
function fmtClock(secs) { return `${Math.floor(secs / 60)}:${String(secs % 60).padStart(2, "0")}`; }
// Local YYYY-MM-DD, optionally offset by N days (used to build the QA date window).
function _todayStr(offsetDays) {
  const d = new Date();
  if (offsetDays) d.setDate(d.getDate() + offsetDays);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

// Difficulty label derived from the puzzle's clue-category spread (change #2).
// More Category-1 (easy type/colour) clues => easier; more Category-4/5
// (lore/stat/anti) clues => harder.
function dailyDifficulty(clues) {
  const cats = (clues || []).map((c) => c.cat || 1);
  const ones = cats.filter((c) => c === 1).length;
  const highs = cats.filter((c) => c >= 4).length;
  if (highs >= 4) return { label: "Evil", cls: "evil" };
  if (highs >= 3) return { label: "Brutal", cls: "brutal" };
  if (ones === 0) return { label: "Hard", cls: "hard" };
  if (ones === 1) return { label: "Challenging", cls: "challenging" };
  if (ones === 2) return { label: "Medium", cls: "medium" };
  return { label: "Easy", cls: "easy" };
}

// Deep-link suffix for each daily pool, so a finished puzzle can be shared:
// ?daily=1 (Gen I) and ?daily=all (mixed / all generations).
function dailyParam(pool) { return pool === "gen1" ? "1" : "all"; }
function _isEvil() { return daily.pool === "evil"; }
// The easy first board offered to new visitors (a copy of a well-loved Monday board).
const STARTER_DATE = "2020-02-01";
function _isStarter() { return daily.pool === "starter"; }
function _isBonus() { return _isEvil() || _isStarter(); } // not a daily: no streak, theme or referral
// Offered the test board until they've SOLVED a daily (here, or on the account
// they've signed in to), or have played the test board itself.
function _isNewcomer() {
  const solved = (p) => { const k = _getStreak(p); return !!(k.best || k.current); };
  const st = _loadDailyProgress(STARTER_DATE, "starter");
  return !solved("gen1") && !solved("mixed") && !(_account && _account.wins > 0) && !(st && st.finished);
}
// Tried a daily but not solved one yet – so don't greet them as brand new.
function _hasPlayedDaily() { return !!(_getStreak("gen1").lastDate || _getStreak("mixed").lastDate); }
// Mon Easy → Sun Evil, with today picked out.
function _weekLadderHtml() {
  const today = (new Date().getDay() + 6) % 7;
  return `<div class="week-ladder" aria-label="Difficulty through the week">${[["Mon", "Easy"], ["Tue", "Medium"], ["Wed", "Challenging"],
    ["Thu", "Hard"], ["Fri", "Hard"], ["Sat", "Brutal"], ["Sun", "Evil"]].map(([d, t], i) =>
    `<span class="wl-day diff-${t.toLowerCase()}${i === today ? " wl-today" : ""}"><b>${d}</b>${t}</span>`).join("")}</div>`;
}
function _refreshStarterCta() {
  const el = $("#starter-cta"); if (!el) return;
  el.classList.toggle("hidden", !_isNewcomer());
  $("#starter-title").textContent = _hasPlayedDaily() ? "🌱 Want some practice? Try a test board" : "🌱 New here? Try a test board first";
  $("#starter-week").innerHTML = _weekLadderHtml();
  const b = $("#go-starter-btn");
  if (b) b.textContent = _loadDailyProgress(STARTER_DATE, "starter") ? "Carry on →" : "Play the test board →";
}
function poolFromParam(v) { return v === "1" ? "gen1" : v === "all" ? "mixed" : null; }
function dailyUrl(pool) {
  // Share via the /d/ path (served by api/share.js) so the link unfurls with a
  // per-day preview card; it redirects real browsers into the SPA at ?daily=…
  if (pool === "starter") return `${window.location.origin}/`;
  if (pool === "evil") return `${window.location.origin}/?evil=1`;
  return `${window.location.origin}/d/${dailyParam(pool)}`;
}
function setDailyUrl(pool) {
  if (pool === "starter") { clearDailyUrl(); return; }
  try { history.replaceState(null, "", `${window.location.pathname}?${pool === "evil" ? "evil=1" : `daily=${dailyParam(pool)}`}`); } catch {}
}
function clearDailyUrl() {
  try { history.replaceState(null, "", window.location.pathname); } catch {}
}

// --- Per-device daily progress (no login): remember how far a player got in
// each day's puzzle, keyed by puzzle date + pool, in localStorage. Restoring a
// finished puzzle re-shows the stats box; restoring an in-progress one puts the
// board, strikes, hints and timer back where they were.
const DAILY_KEY_PREFIX = "pc_daily:";
function _dailyKey(date, pool) { return `${DAILY_KEY_PREFIX}${date}:${pool}`; }

// Per-device daily WIN streak, kept SEPARATELY for each pool (Gen I / All-gens),
// login-free in localStorage. It counts consecutive puzzle DATES you SOLVED that
// pool's daily; a loss or a missed day breaks it (resets to 0). Stored apart from
// the per-day records so pruning old days never wipes the streak.
function _streakKey(pool) { return `pc_streak:${pool}`; }
function _getStreak(pool) {
  try {
    const r = JSON.parse(localStorage.getItem(_streakKey(pool)));
    if (r && typeof r.current === "number")
      return { current: r.current, best: r.best || r.current, lastDate: r.lastDate || null, lastWon: !!r.lastWon };
  } catch {}
  return { current: 0, best: 0, lastDate: null, lastWon: false };
}
function _daysApart(a, b) { // whole days from date-string a to b (b - a)
  return Math.round((new Date(`${b}T00:00:00`) - new Date(`${a}T00:00:00`)) / 86400000);
}
// One-time (per device, per pool) backfill: reconstruct the player's real win
// streak from the server (daily_attempts) so long-time daily players don't reset
// to 1 now that streaks exist. Takes the higher of {server, whatever's local},
// then the local record is authoritative going forward.
async function _seedStreaksFromServer() {
  try {
    const { data, error } = await sb.rpc("daily_streak");
    if (error || !data) return;
    data.forEach((row) => {
      const pool = row.pool;
      if (pool !== "gen1" && pool !== "mixed") return;
      const flag = `pc_streak_sync:${pool}`;
      try { if (localStorage.getItem(flag)) return; } catch { return; } // already backfilled
      const srvCur = row.current || 0;
      const loc = _getStreak(pool);
      const merged = {
        current: Math.max(loc.current || 0, srvCur),
        best: Math.max(loc.best || 0, row.best || 0, srvCur, loc.current || 0),
        lastDate: srvCur > (loc.current || 0) ? (row.last_win || loc.lastDate) : loc.lastDate,
        lastWon: srvCur > (loc.current || 0) ? true : loc.lastWon,
      };
      try {
        localStorage.setItem(_streakKey(pool), JSON.stringify(merged));
        localStorage.setItem(flag, "1");
      } catch {}
    });
    renderLandingStreaks();
  } catch (e) { console.error(e); }
}

function _updateDailyStreak() {
  if (daily.practice || daily.qa || _isBonus() || !daily.date || !daily.pool) return; // tutorial/QA/bonus boards never count
  const s = _getStreak(daily.pool);
  if (s.lastDate === daily.date) return; // this date already counted (e.g. re-finish)
  const won = daily.outcome === "win";
  if (won) {
    // Extend only if yesterday's puzzle was also solved; otherwise a fresh streak of 1.
    if (s.lastWon && s.lastDate && _daysApart(s.lastDate, daily.date) === 1) s.current = (s.current || 0) + 1;
    else s.current = 1;
    s.best = Math.max(s.best || 0, s.current);
    delete s.brokenFrom; delete s.brokenOn;
  } else {
    // A loss breaks the win streak – remember what it was so gems can save it.
    if ((s.current || 0) >= 1) { s.brokenFrom = s.current; s.brokenOn = daily.date; }
    s.current = 0;
  }
  s.lastDate = daily.date;
  s.lastWon = won;
  try { localStorage.setItem(_streakKey(daily.pool), JSON.stringify(s)); } catch {}
}
function _saveDailyProgress() {
  if (daily.practice || daily.qa) return; // the tutorial and QA games are never cached
  if (!daily.date || !daily.pool) return;
  try {
    localStorage.setItem(_dailyKey(daily.date, daily.pool), JSON.stringify({
      v: 1, date: daily.date, pool: daily.pool,
      revealed: daily.revealed, bluesFound: daily.bluesFound, mistakes: daily.mistakes,
      hintsUsed: daily.hintsUsed, revealedHints: daily.revealedHints, shownHintIdx: daily.shownHintIdx,
      noMoreHints: daily.noMoreHints, taps: daily.taps, elapsedMs: dailyElapsedMs(),
      finished: daily.finished, outcome: daily.outcome, solution: daily.solution,
      solutionClues: daily.solutionClues, attemptId: daily.attemptId, rating: daily.rating,
      sealed: daily.sealed, sig: daily.sig,
      clueDone: daily.clueDone, clueLeft: daily.clueLeft, notes: daily.notes,
    }));
  } catch {}
  _pruneDailyProgress();
}
function _loadDailyProgress(date, pool) {
  try {
    const raw = localStorage.getItem(_dailyKey(date, pool));
    if (!raw) return null;
    const s = JSON.parse(raw);
    return (s && s.date === date && s.pool === pool) ? s : null;
  } catch { return null; }
}
function _pruneDailyProgress() {
  // Drop saved dailies from earlier days (date is YYYY-MM-DD, so string compare
  // is chronological). Keeps localStorage tidy – only the current date survives.
  try {
    for (let i = localStorage.length - 1; i >= 0; i--) {
      const k = localStorage.key(i);
      if (k && k.startsWith(DAILY_KEY_PREFIX) && !/:(evil|starter)$/.test(k)) { // bonus boards are kept
        const d = k.slice(DAILY_KEY_PREFIX.length).split(":")[0];
        if (d && daily.date && d < daily.date) localStorage.removeItem(k);
      }
    }
  } catch {}
}

// Pause/resume the daily timer (banks active time on pause; only resumes while
// the daily screen is actually showing). Idempotent, so repeated events are safe.
function dailyPauseTimer() {
  if (daily.timerOn && daily.runningSince != null && !daily.finished) {
    daily.elapsedMs += Date.now() - daily.runningSince;
    daily.runningSince = null;
    _saveDailyProgress();
  }
}
function dailyResumeTimer() {
  if (daily.timerOn && daily.runningSince == null && !daily.finished
      && $("#screen-daily").classList.contains("active")) {
    daily.runningSince = Date.now();
  }
}

function initDaily() {
  $("#go-evil-btn").addEventListener("click", openEvil);
  $("#go-starter-btn").addEventListener("click", () => startDaily("starter", { date: STARTER_DATE }));
  $("#dwelcome-easy").addEventListener("click", () => { closeDailyWelcome(); startDaily("starter", { date: STARTER_DATE, skipWelcome: true }); });
  $("#evil-back-btn").addEventListener("click", () => { clearDailyUrl(); showScreen("landing"); });
  $("#daily-gen1-btn").addEventListener("click", () => startDaily("gen1"));
  $("#daily-mixed-btn").addEventListener("click", () => startDaily("mixed"));
  $("#daily-exit-btn").addEventListener("click", () => { _closeNotePalette(); if (tutorial.active) logDailyEvent("tutorial_exit"); endCoach(); dailyPauseTimer(); daily.qa = false; daily.qaQueue = []; daily.qaIndex = 0; if (_isEvil() && !daily.practice) { openEvil(); return; } clearDailyUrl(); showScreen("landing"); });
  $("#daily-hint-btn").addEventListener("click", dailyRequestHint);
  $("#daily-tutorial-btn").addEventListener("click", () => startPractice(daily.pool));
  // Daily welcome pop-up
  $("#dwelcome-start").addEventListener("click", () => { closeDailyWelcome(); if (_dailyBegin) _dailyBegin(); });
  $("#dwelcome-tutorial").addEventListener("click", () => { const p = daily.pool; closeDailyWelcome(); startPractice(p); });
  // Interactive tutorial coach
  $("#coach-next").addEventListener("click", coachNext);
  $("#coach-back").addEventListener("click", coachBack);
  $("#coach-skip").addEventListener("click", () => { if (tutorial.active) logDailyEvent("tutorial_skip"); endCoach(); });
  const qaBack = $("#daily-qa-back");
  if (qaBack) qaBack.addEventListener("click", () => showQaOverview());
  // QA dashboard tabs: one section at a time (remembered on this device).
  $all(".qa-nav-btn").forEach((b) => b.addEventListener("click", () => _qaShowPanel(b.dataset.panel)));
  const qaHome = $("#qa-home-btn2");
  if (qaHome) qaHome.addEventListener("click", () => {
    daily.qa = false; daily.qaQueue = []; daily.qaIndex = 0;
    clearDailyUrl(); showScreen("landing");
  });
  // Daily share pop-up
  $("#dshare-copy").addEventListener("click", dailyCopyText);
  $("#dshare-text").addEventListener("click", dailyShareText);
  $("#dshare-other").addEventListener("click", () => {
    closeDailyShareModal();
    if (_isEvil()) openEvil(); else startDaily(daily.pool === "gen1" ? "mixed" : "gen1");
  });
  $("#dshare-close").addEventListener("click", closeDailyShareModal);
  $("#dshare-pokedex").addEventListener("click", () => { closeDailyShareModal(); openPokedex(daily.pool === "gen1" ? "gen1" : "all"); });
  $("#daily-share-modal").addEventListener("click", (e) => {
    if (e.target === $("#daily-share-modal")) closeDailyShareModal(); // tap backdrop
  });
}

function _dailyReset() {
  daily.theme = null; daily._themeKey = null;
  daily.tiles = []; daily.clues = []; daily.revealedHints = []; daily.newCatches = null; daily.evilGems = null;
  daily.revealed = {}; daily.bluesFound = 0; daily.mistakes = 0; daily.hintsUsed = 0;
  daily.shownHintIdx = []; daily.noMoreHints = false;
  daily.startedAt = null; daily.finished = false; daily.outcome = null;
  daily.solution = null; daily.solutionClues = null;
  daily.taps = []; daily.attemptId = null; daily.rating = null;
  daily.elapsedMs = 0; daily.runningSince = null; daily.timerOn = false;
  daily.sealed = null; daily.key = null; daily.sig = null;
  daily.clueDone = {}; daily.clueLeft = {}; daily.notes = {}; _closeNotePalette();
  daily.practice = false;
  daily.qa = false; daily.qaView = false; // qaQueue/qaIndex left alone (span multiple boards)
}

// A fixed, self-contained example board used by the "Play a test game" tutorial
// – the real Wed 19 Aug Gen I daily (fossils, shells, horns, Cubone the orphan,
// Machamp's arms), chosen to show off non-type clues. Colours/clues/hints live
// entirely client-side (like an unsealed daily) so it plays with zero network
// and is never cached.
const PRACTICE_BLUES = [
  [2, "Nidoking", 34], [3, "Cubone", 104], [4, "Kabutops", 141], [5, "Machamp", 68],
  [9, "Rhydon", 112], [13, "Psyduck", 54], [16, "Aerodactyl", 142], [18, "Omastar", 139],
  [20, "Starmie", 121],
];
const PRACTICE_NEUTRALS = [
  [0, "Pikachu", 25], [1, "Gengar", 94], [6, "Weezing", 110], [7, "Ninetales", 38],
  [8, "Haunter", 93], [10, "Snorlax", 143], [11, "Koffing", 109], [12, "Jolteon", 135],
  [14, "Meowth", 52], [15, "Arcanine", 59], [17, "Electabuzz", 125], [19, "Vulpix", 37],
  [21, "Vaporeon", 134], [22, "Growlithe", 58], [23, "Persian", 53], [24, "Raichu", 26],
];
const PRACTICE_CLUES = [
  { word: "FOSSIL", number: 3, cat: 4, t: [4, 16, 18], explain: "They were all revived from prehistoric fossils." },
  { word: "MISTY", number: 2, cat: 3, t: [13, 20], explain: "Both are on the team of Water-type gym leader Misty." },
  { word: "HORN", number: 2, cat: 2, t: [2, 9], explain: "Each has a prominent horn." },
  { word: "ORPHAN", number: 1, cat: 4, t: [3], explain: "Cubone wears the skull of its lost mother – the 'Lonely' Pokémon." },
  { word: "ARMS", number: 1, cat: 2, t: [5], explain: "Machamp and its four muscular arms." },
];
const PRACTICE_HINTS = [
  { word: "SICKLE", number: 1, cat: 2, t: [4], explain: "Kabutops slashes with its scythe-like blades." },
  { word: "SPIRAL", number: 1, cat: 2, t: [18], explain: "Omastar's coiled, spiral ammonite shell." },
  { word: "FANGS", number: 1, cat: 2, t: [16], explain: "The sharp fangs lining Aerodactyl's jaws." },
  { word: "HEADACHE", number: 1, cat: 4, t: [13], explain: "Psyduck's endless psychic headache." },
  { word: "GEM", number: 1, cat: 2, t: [20], explain: "The jewelled core at the centre of Starmie." },
  { word: "DRILL", number: 1, cat: 2, t: [9], explain: "The drill-like horn on Rhydon's snout." },
  { word: "ROYALTY", number: 1, cat: 4, t: [2], explain: "‘King’ is right there in Nidoking's name." },
  { word: "SKULL", number: 1, cat: 2, t: [3], explain: "The skull helmet Cubone wears." },
  { word: "MUSCLE", number: 1, cat: 3, t: [5], explain: "Machamp's four bulging arms." },
];

function startPractice(fromPool) {
  _closeNotePalette();
  closeDailyWelcome();
  dailyPauseTimer();
  _dailyReset();
  daily.practice = true;
  daily.pool = "gen1"; // keeps internal helpers happy; the UI shows "Test game"
  daily.date = "practice";
  daily.bluesTotal = 9;
  const tiles = [];
  const c = {};
  PRACTICE_BLUES.forEach(([pos, name, id]) => { tiles.push({ name, pokemon_id: id, position: pos }); c[String(pos)] = "blue"; });
  PRACTICE_NEUTRALS.forEach(([pos, name, id]) => { tiles.push({ name, pokemon_id: id, position: pos }); c[String(pos)] = "neutral"; });
  tiles.sort((a, b) => a.position - b.position);
  daily.tiles = tiles;
  daily.key = { c, h: PRACTICE_HINTS, k: PRACTICE_CLUES };
  daily.clues = _dailyStripClues(PRACTICE_CLUES);
  daily.sig = _dailySig(daily.tiles, daily.clues);
  daily.startedAt = Date.now();
  daily.elapsedMs = 0; daily.runningSince = Date.now(); daily.timerOn = true;
  clearDailyUrl();
  showScreen("daily");
  renderDaily();
  startCoach(fromPool === "mixed" ? "mixed" : "gen1"); // launch the step-by-step walkthrough
}

// ---- Daily welcome pop-up -------------------------------------------------
// Shown when opening a fresh daily (Gen I or all-gens). `begin` starts the real
// attempt (deferred so the player can pick Start vs the tutorial first).
let _dailyBegin = null;
function showDailyWelcome(pool, begin) {
  _dailyBegin = begin;
  const modal = $("#daily-welcome-modal");
  if (!modal) { begin(); return; } // safety: no modal → just start
  const diff = dailyDifficulty(daily.clues);
  const poolLabel = pool === "gen1" ? "Gen I" : "All-gens";
  const offerEasy = !_isBonus() && diff.cls !== "easy" && _isNewcomer();
  const tough = offerEasy && ["hard", "brutal", "evil"].includes(diff.cls);
  $("#dwelcome-easy").classList.toggle("hidden", !offerEasy);
  $("#dwelcome-easy-note").classList.toggle("hidden", !offerEasy);
  $("#dwelcome-easy-note").textContent = _hasPlayedDaily() ? "🌱 Want some practice first? Try an easy test board."
    : tough
    ? "👋 First time? Today's is one of the tougher puzzles of the week, so try a test board before you take it on."
    : "👋 First time? Try an easy test board before you take on today's puzzle.";
  $("#dwelcome-date").textContent = _isStarter() ? "🌱 Test board" : _isEvil() ? `😈 ${_evilTitle()} · up to ${EVIL_GEMS_CLEAN} 💎` : `${poolLabel} daily · ${_dailyDateTitle()}`;
  $("#dwelcome-diff").innerHTML = `Difficulty: <span class="daily-diff diff-${diff.cls}">${diff.label}</span>`;
  _renderWelcomeTheme();
  modal.classList.remove("hidden");
}
function closeDailyWelcome() {
  const modal = $("#daily-welcome-modal");
  if (modal) modal.classList.add("hidden");
}

// ---- Interactive tutorial (coach) ----------------------------------------
// A floating step card walks a first-timer through the practice board, one tip
// at a time, with a couple of "your turn" moments where they actually tap a
// tile. `pool` is the daily they came from, so the last step can drop them into
// today's real puzzle.
const tutorial = { active: false, step: 0, pool: "gen1", satisfied: false, maxLogged: 0 };
const TUTORIAL_STEPS = [
  { title: "Welcome! 👋",
    body: "This is a quick practice board. The goal: find all <strong>9 blue Pokémon</strong> hidden among the 25 tiles." },
  { title: "Read the clues",
    body: "The clues up here point to your Pokémon. <strong>FOSSIL × 3</strong> means three of the tiles are related to fossils – perhaps they're Pokémon revived from fossils?",
    spot: "#daily-clues" },
  { title: "Your turn 🕹️",
    body: "Tap one of the three <strong>FOSSIL</strong> Pokémon – Kabutops, Aerodactyl or Omastar – on the board to reveal it.",
    spot: "#daily-board", interactive: true, pos: "top" },
  { title: "Right and wrong",
    body: "A correct guess turns <strong>blue</strong>. A wrong tap is a <strong>strike</strong> (turns yellow) – you get 4, and the 5th ends the game. So read the clues before you tap.",
    spot: "#daily-statbar" },
  { title: "Need a nudge?",
    body: "Stuck on a tile? Tap <strong>💡 Reveal an extra clue</strong> for a hint pointing at one Pokémon you still need.",
    spot: "#daily-hint-btn" },
  { title: "Handy tools",
    body: "Tap a <strong>clue</strong> to grey it out once you've found its Pokémon, or <strong>press &amp; hold a clue</strong> to adjust how many of its Pokémon you've still to find. <strong>Press &amp; hold a tile</strong> to jot a colour note – handy on harder days when clues overlap.",
    spot: "#daily-clues" },
  { title: "Catch them all 📕",
    body: "Win a daily and its Pokémon are <strong>caught</strong> for your Pokédex (the 📕 button, top right). Any Pokémon an extra clue pointed to <strong>gets away</strong> – and catch the same one 10 times to make it <strong>✨ shiny</strong>.",
    spot: "#hdr-pokedex" },
  { title: "Streaks & gems 💎",
    body: "Win day after day to build a <strong>🔥 streak</strong>. Share your result: when a friend finishes that day's puzzle from your link, you earn <strong>gems</strong> – spend 25 to <strong>save a broken streak</strong> or 75 to <strong>roll a random Pokémon</strong>." },
  { title: "Keep it safe 👤",
    body: "No sign-up needed – your progress is kept on this device. Tap <strong>👤</strong> to save it with your email or a save code, so you never lose it and can play on any device.",
    spot: "#hdr-account" },
  { title: "You're ready! 🎉",
    body: "Two puzzles drop daily (Gen I and all-gens), getting tougher Mon → Sun. Finish this practice board whenever – or jump straight into today's puzzle.",
    final: true },
];

function startCoach(pool) {
  tutorial.active = true; tutorial.step = 0; tutorial.pool = pool; tutorial.satisfied = false;
  tutorial.maxLogged = 0;
  logDailyEvent("tutorial_start");
  renderCoach();
}
function _clearCoachSpot() {
  $all(".coach-spotlight").forEach((el) => el.classList.remove("coach-spotlight"));
}
function renderCoach() {
  const el = $("#daily-coach");
  if (!el) return;
  const s = TUTORIAL_STEPS[tutorial.step];
  _clearCoachSpot();
  el.classList.toggle("coach-top", s.pos === "top"); // pin to top so it never sits under the board
  if (s.spot) { const t = $(s.spot); if (t) t.classList.add("coach-spotlight"); }
  $("#coach-progress").textContent = `Step ${tutorial.step + 1} of ${TUTORIAL_STEPS.length}`;
  // Funnel tracking: log each step the first time it's reached this run.
  if (tutorial.step + 1 > tutorial.maxLogged) {
    tutorial.maxLogged = tutorial.step + 1;
    logDailyEvent(`tutorial_step_${tutorial.maxLogged}`);
  }
  $("#coach-title").innerHTML = s.title;
  $("#coach-body").innerHTML = s.body;
  tutorial.satisfied = false;
  const interactive = !!s.interactive;
  $("#coach-nudge").classList.toggle("hidden", !interactive);
  $("#coach-back").classList.toggle("hidden", tutorial.step === 0);
  $("#coach-skip").classList.toggle("hidden", s.final);
  const nextBtn = $("#coach-next");
  if (s.final) {
    nextBtn.textContent = `Play today's ${tutorial.pool === "gen1" ? "Gen I" : "All-gens"} puzzle`;
    nextBtn.classList.remove("hidden");
  } else if (interactive) {
    nextBtn.classList.add("hidden"); // revealed by a correct tap
  } else {
    nextBtn.textContent = "Next →";
    nextBtn.classList.remove("hidden");
  }
  el.classList.remove("hidden");
}
function coachNext() {
  const s = TUTORIAL_STEPS[tutorial.step];
  if (s.final) { logDailyEvent("tutorial_complete"); endCoach(); startDaily(tutorial.pool, { skipWelcome: true }); return; }
  if (tutorial.step < TUTORIAL_STEPS.length - 1) { tutorial.step += 1; renderCoach(); }
}
function coachBack() {
  if (tutorial.step > 0) { tutorial.step -= 1; renderCoach(); }
}
function endCoach() {
  tutorial.active = false;
  _clearCoachSpot();
  const el = $("#daily-coach");
  if (el) el.classList.add("hidden");
}
// Called from dailyRevealTile: a correct tap satisfies the interactive step.
function tutorialOnReveal(colour) {
  if (!tutorial.active) return;
  const s = TUTORIAL_STEPS[tutorial.step];
  if (!s || !s.interactive || tutorial.satisfied) return;
  if (colour === "blue") {
    tutorial.satisfied = true;
    $("#coach-nudge").classList.add("hidden");
    $("#coach-title").innerHTML = "Nice one! ✅";
    $("#coach-body").innerHTML = "That's a correct guess – it turns <strong>blue</strong>. Keep going, or tap <strong>Next</strong>.";
    const nextBtn = $("#coach-next");
    nextBtn.textContent = "Next →";
    nextBtn.classList.remove("hidden");
  }
}

async function startDaily(pool, opts = {}) {
  const evil = pool === "evil", bonus = evil || pool === "starter";
  try {
    closeDailyWelcome(); endCoach();
    try { await ensureAuth(); } catch (e) { console.error(e); } // may fail offline; carry on
    let date = null, tiles = null, sealed = null, cluesOnline = null;
    // Preferred path: get the whole puzzle "sealed" so it can be played offline.
    try {
      const { data, error } = evil
        ? await sb.rpc("get_evil_puzzle", { p_date: opts.date })
        : bonus ? await sb.rpc("get_daily_qa", { p_date: opts.date, p_pool: pool })
        : await sb.rpc("get_daily_full", { p_pool: pool });
      if (error) throw error;
      const row = data && data[0];
      if (row) {
        date = row.puzzle_date;
        tiles = (row.tiles || []).slice().sort((a, b) => a.position - b.position);
        sealed = row.sealed || null;
      }
    } catch (e) { console.error(e); }
    // Fallback: older DB without get_daily_full → colour-hidden online mode.
    if (!date && !bonus) {
      try {
        const { data, error } = await sb.rpc("get_daily_puzzle", { p_pool: pool });
        if (error) throw error;
        const row = data && data[0];
        if (row) {
          date = row.puzzle_date;
          tiles = (row.tiles || []).slice().sort((a, b) => a.position - b.position);
          cluesOnline = row.clues || [];
        }
      } catch (e) { console.error(e); }
    }
    // Last resort: fully offline at load – resume the most recent saved puzzle
    // for this pool if we cached its sealed blob earlier.
    if (!date) {
      const s = bonus ? _loadDailyProgress(opts.date, pool) : _latestSavedForPool(pool);
      if (s) { date = s.date; sealed = s.sealed; }
    }
    if (!date) { toast(bonus ? "Couldn't load that board – check your connection." : "No daily puzzle available yet – check back soon."); return; }

    _dailyReset();
    daily.pool = pool;
    daily.date = date;
    daily.bluesTotal = 9;
    if (sealed) {
      daily.sealed = sealed;
      try { daily.key = _dailyUnseal(sealed); } catch (e) { console.error(e); daily.key = null; }
    }
    daily.clues = daily.key ? _dailyStripClues(daily.key.k) : (cluesOnline || []);
    if (tiles) daily.tiles = tiles;
    daily.sig = _dailySig(daily.tiles, daily.clues);
    setRoomPill(null);
    setDailyUrl(pool); // reflect which daily this is in the URL (shareable)

    // Already played (or partway through) on this device today? Restore it and
    // DON'T start a new attempt or reset the timer. A finished puzzle re-opens
    // straight to the stats box; an in-progress one resumes where it left off.
    // BUT if the board was re-authored since (signature changed – e.g. a mid-day
    // difficulty swap), ignore the stale record and start the new puzzle fresh.
    const saved = _loadDailyProgress(daily.date, pool);
    if (saved && saved.sig && daily.sig && saved.sig !== daily.sig) {
      try { localStorage.removeItem(_dailyKey(daily.date, pool)); } catch {}
    } else if (saved) {
      daily.revealed = saved.revealed || {};
      daily.bluesFound = saved.bluesFound || 0;
      daily.mistakes = saved.mistakes || 0;
      daily.hintsUsed = saved.hintsUsed || 0;
      daily.revealedHints = saved.revealedHints || [];
      daily.shownHintIdx = saved.shownHintIdx || [];
      daily.noMoreHints = !!saved.noMoreHints;
      daily.taps = saved.taps || [];
      daily.elapsedMs = saved.elapsedMs || 0;
      daily.finished = !!saved.finished;
      daily.outcome = saved.outcome || null;
      daily.solution = saved.solution || null;
      daily.solutionClues = saved.solutionClues || null;
      daily.attemptId = saved.attemptId || null;
      daily.rating = saved.rating || null;
      daily.clueDone = saved.clueDone || {};
      daily.clueLeft = saved.clueLeft || {};
      daily.notes = saved.notes || {};
      daily.timerOn = !daily.finished;
      daily.runningSince = daily.finished ? null : Date.now();
      showScreen("daily");
      renderDaily();
      return;
    }

    // Missed yesterday (or lost it) with a streak worth saving? Offer gems first.
    if (!opts.skipStreakOffer && !bonus) await _maybeOfferStreakSave(pool);

    // Fresh start. Actually beginning the attempt (timer + logging) is deferred
    // to begin() so we can first show the welcome pop-up (Start / tutorial).
    const begin = async () => {
      daily.startedAt = Date.now();
      daily.elapsedMs = 0; daily.runningSince = Date.now(); daily.timerOn = true;
      showScreen("daily");
      renderDaily();
      try {
        const { data: aid } = await sb.rpc("daily_start_attempt", { p_date: daily.date, p_pool: pool });
        daily.attemptId = aid || null;
      } catch (err) { console.error(err); }
      _saveDailyProgress();
    };
    if (opts.skipWelcome) { await begin(); return; }
    // Show the board (paused, dimmed) behind the welcome pop-up for context.
    showScreen("daily");
    renderDaily();
    showDailyWelcome(pool, begin);
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't load the daily puzzle.");
  }
}

// ============================================================================
// QA / playtest mode (change #5) – URL-gated with ?qa=1. Loads every board in a
// date window and plays them back-to-back with the normal daily engine; after
// each board the tester leaves a rating + note, saved to the daily_feedback
// table (read back here via Supabase to fix boards). Nothing is cached locally
// and no player attempt is logged.
// ============================================================================
const QA_WINDOW_DAYS = 63; // how far ahead to pull upcoming boards for QA (boards are made 8 weeks ahead)
// The QA secret from the ?qa=<token> URL. Any value opens the QA page (viewing),
// but feedback is only stamped `trusted` (and thus acted on by the nightly
// generator) when this matches the server's stored secret. Captured at boot.
let qaSecret = null;

// The QA overview: a grid of the upcoming days (two boards each). Colours:
// blue = created, not tested yet (tap to test); green = tested, nothing
// outstanding; red = tested with a note not yet addressed; black = not created.
async function showQaOverview() {
  try { await ensureAuth(); } catch (e) { console.error(e); }
  daily.qa = false; // between boards
  try { history.replaceState(null, "", `${window.location.pathname}?qa=${encodeURIComponent(qaSecret || "1")}`); } catch {}
  let rows = [];
  try {
    const { data, error } = await sb.rpc("daily_qa_overview", { p_from: _todayStr(), p_to: _todayStr(QA_WINDOW_DAYS) });
    if (error) throw error;
    rows = data || [];
  } catch (err) { console.error(err); toast("Couldn't load the QA overview."); }
  daily.qaOverview = rows;
  try {
    const { data } = await sb.rpc("list_daily_themes", { p_from: _todayStr(), p_to: _todayStr(QA_WINDOW_DAYS) });
    _qaThemes = {}; (data || []).forEach((t) => (_qaThemes[t.theme_date] = t));
  } catch (_) { _qaThemes = {}; }
  loadQaEvil();
  showScreen("qa");
  let tab = "boards"; try { tab = localStorage.getItem("pc_qa_tab") || "boards"; } catch (_) {}
  _qaShowPanel(tab);
  renderQaOverview();
  loadQaComments();
  loadQaStats();
}

let _qaThemes = {}; // date -> {name, emoji} for special-occasion boards

function _qaShowPanel(name) {
  if (!["boards", "comments", "stats"].includes(name)) name = "boards";
  $all(".qa-panel").forEach((p) => p.classList.toggle("hidden", p.id !== `qa-panel-${name}`));
  $all(".qa-nav-btn").forEach((b) => b.classList.toggle("active", b.dataset.panel === name));
  try { localStorage.setItem("pc_qa_tab", name); } catch (_) {}
  window.scrollTo(0, 0);
}

// Small count badge on a QA nav button (hidden when zero).
function _qaBadge(id, n, suffix) {
  const el = document.getElementById(id);
  if (!el) return;
  el.textContent = suffix ? `${n} ${suffix}` : String(n);
  el.classList.toggle("hidden", !n);
}

// Owner comment moderation on the QA page (needs the secret QA link).
let _qaShowOlderComments = false;
async function loadQaComments() {
  const el = $("#qa-comments");
  if (!el) return;
  el.innerHTML = `<div class="qa-stats-title">Comments</div><div class="qa-stats-loading">Loading…</div>`;
  let rows = [];
  try {
    const { data, error } = await sb.rpc("list_daily_comments_admin", { p_secret: qaSecret, p_limit: 100 });
    if (error) throw error;
    rows = data || [];
  } catch (err) {
    console.error(err);
    el.innerHTML = `<div class="qa-stats-title">Comments</div><div class="qa-stats-loading">Moderation needs your private QA link.</div>`;
    return;
  }
  const hidden = rows.filter((r) => r.status === "hidden").length;
  _qaBadge("qa-badge-comments", hidden, "to review");
  // Show the last week (plus anything hidden awaiting review); older on request.
  const weekAgo = Date.now() - 7 * 864e5;
  const isRecent = (r) => r.status === "hidden" || new Date(r.created_at).getTime() >= weekAgo;
  const olderCount = rows.filter((r) => !isRecent(r)).length;
  const shown = _qaShowOlderComments ? rows : rows.filter(isRecent);
  const items = shown.map((r) => `<div class="qa-cmt ${r.status === "hidden" ? "qa-cmt-hidden" : ""}">
      <div class="qa-cmt-meta">${r.pool === "evil" ? _evilTitle(r.puzzle_date) : `${escapeHtml(r.puzzle_date)} · ${r.pool === "gen1" ? "Gen I" : "All-gens"}`} ·
        <strong>${escapeHtml(r.username)}</strong> · ${_cmtAgo(r.created_at)}
        ${r.status === "hidden" ? `<span class="qa-cmt-flag">Hidden${r.report_count ? ` · ${r.report_count} report${r.report_count === 1 ? "" : "s"}` : ""}</span>` : ""}
      </div>
      <div class="qa-cmt-body">${escapeHtml(r.body)}</div>
      <div class="qa-cmt-actions">
        ${r.status === "hidden"
          ? `<button class="btn btn-ghost btn-mini" data-act="restore" data-id="${r.id}">Restore</button>`
          : `<button class="btn btn-ghost btn-mini" data-act="hide" data-id="${r.id}">Hide</button>`}
        <button class="btn btn-ghost btn-mini" data-act="remove" data-id="${r.id}">Delete</button>
      </div>
    </div>`).join("");
  el.innerHTML = `<div class="qa-stats-title">Comments</div>
    <div class="qa-stats-note">${rows.length} comment${rows.length === 1 ? "" : "s"}${hidden ? ` · <strong>${hidden} hidden awaiting review</strong>` : ""}. Showing the last 7 days (and anything hidden). Reported comments are hidden automatically until you restore them.</div>
    ${items || `<div class="qa-stats-loading">${rows.length ? "No comments in the last week." : "No comments yet."}</div>`}
    ${olderCount ? `<button class="btn btn-ghost btn-mini qa-cmt-older" id="qa-cmt-older">${_qaShowOlderComments ? "Hide older comments" : `Show ${olderCount} older comment${olderCount === 1 ? "" : "s"}`}</button>` : ""}`;
  const olderBtn = $("#qa-cmt-older");
  if (olderBtn) olderBtn.addEventListener("click", () => { _qaShowOlderComments = !_qaShowOlderComments; loadQaComments(); });
  $all("[data-act]", el).forEach((b) => b.addEventListener("click", async () => {
    if (b.dataset.act === "remove" && !confirm("Delete this comment permanently?")) return;
    try {
      const { error } = await sb.rpc("moderate_daily_comment", { p_id: b.dataset.id, p_action: b.dataset.act, p_secret: qaSecret });
      if (error) throw error;
      loadQaComments();
    } catch (err) { console.error(err); toast("Couldn't update that comment."); }
  }));
}

// Owner analytics panel at the bottom of the QA page (single RPC → jsonb blob).
async function loadQaStats() {
  const el = $("#qa-stats");
  if (!el) return;
  el.innerHTML = `<div class="qa-stats-title">Usage stats</div><div class="qa-stats-loading">Loading…</div>`;
  try {
    const [{ data, error }, comp, feat] = await Promise.all([
      sb.rpc("daily_stats"),
      Promise.resolve(sb.rpc("daily_completion_stats")).catch(() => ({})),
      Promise.resolve(sb.rpc("feature_stats")).catch(() => ({})),
      Promise.resolve(sb.rpc("nudge_stats")).catch(() => ({})),
      Promise.resolve(sb.rpc("starter_stats")).catch(() => ({})),
    ]).then((r) => { _qaNudge = (r[3] && r[3].data) || null; _qaStarter = (r[4] && r[4].data) || null; return r; });
    if (error) throw error;
    renderQaStats(data || {}, (comp && comp.data) || null, (feat && feat.data) || null);
  } catch (err) {
    console.error(err);
    el.innerHTML = `<div class="qa-stats-title">Usage stats</div><div class="qa-stats-loading">Couldn't load stats.</div>`;
  }
}

function _pct(n, d) { return d ? Math.round((100 * n) / d) : 0; }
const _RATING_LABEL = {
  way_too_easy: "😴 Way too easy", slightly_easy: "🙂 Slightly easy",
  just_right: "😊 Just right", slightly_hard: "🥵 Slightly hard", way_too_hard: "💀 Way too hard",
};
const _RATING_ORDER = ["way_too_easy", "slightly_easy", "just_right", "slightly_hard", "way_too_hard"];

// "Completions" table: people who finished each pool's daily.
function _qaCompletionsHtml(c) {
  if (!c) return "";
  const row = (label, r) => r ? `<tr><td>${label}</td><td>${r.gen1}</td><td>${r.mixed}</td><td><strong>${r.total}</strong></td></tr>` : "";
  const fmt = (d) => d ? new Date(d + "T12:00:00").toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short", year: "numeric" }) : "–";
  return `
    <div class="qa-stats-sec">Completions</div>
    <table class="qa-stats-tbl"><thead><tr><th></th><th>Gen I</th><th>All-gens</th><th>Total</th></tr></thead><tbody>
      ${row("Today", c.today)}${row("Yesterday", c.yesterday)}${row("Daily average", c.average)}${row("Best day", c.best)}
    </tbody></table>
    <div class="qa-stats-note">Best day was ${fmt(c.best && c.best.date)}. Average covers full days since ${fmt(c.since)}. Total counts each person once, even if they finished both boards.</div>`;
}

// Share-message test results: which result-card message gets the most shares.
let _qaNudge = null;
const _NUDGE_LABEL = { control: "No message (control)", whatsapp: "💬 A friend on WhatsApp", kids: "🎒 A kid you know (Mon–Wed)",
  expert: "🧠 The biggest expert you know (Thu–Sun wins)", stuck: "🆘 Who'd have cracked it? (losses)",
  gems: "Round 1: 💎 10 gems per friend", challenge: "Round 1: ⚔️ Challenge a friend",
  streak: "Round 1: 🛡️ Save a broken streak", pokedex: "Round 1: 🎲 Gems for a random Pokémon" };
let _qaStarter = null;
// New players since the easy first board launched, by which board they began on.
function _qaStarterHtml(rows) {
  if (!rows || !rows.length) return "";
  return `
    <div class="qa-stats-sec">🌱 New players: test board first</div>
    <table class="qa-stats-tbl"><thead><tr><th>Started on</th><th>Players</th><th>Won it</th><th>Finished a daily</th><th>Came back another day</th></tr></thead>
      <tbody>${rows.map((r) => `<tr><td>${r.easy ? "🌱 The test board" : "A daily puzzle"}</td><td>${r.players}</td>
        <td>${_pct(r.won, r.players)}%</td><td>${_pct(r.daily, r.players)}%</td><td><strong>${_pct(r.back, r.players)}%</strong></td></tr>`).join("")}</tbody></table>
    <div class="qa-stats-note">Only players whose first ever game was after it launched. Before it, about 13% came back another day. Wait for 50+ players in each row.</div>`;
}
function _qaNudgeHtml(rows) {
  if (!rows) return "";
  const body = rows.length ? rows.slice().sort((a, b) => (b.shared / (b.seen || 1)) - (a.shared / (a.seen || 1))).map((r) =>
    `<tr><td>${_NUDGE_LABEL[r.variant] || escapeHtml(r.variant)}</td><td>${r.seen}</td><td>${r.shared}</td>
     <td><strong>${_pct(r.shared, r.seen)}%</strong></td><td>${r.friends}</td></tr>`).join("")
    : `<tr><td colspan="5">No data yet – started 11 Dec 2026.</td></tr>`;
  return `
    <div class="qa-stats-sec">Share-message test</div>
    <table class="qa-stats-tbl"><thead><tr><th>Message on the result card</th><th>Seen</th><th>Shared</th><th>Share rate</th><th>Friends played</th></tr></thead>
      <tbody>${body}</tbody></table>
    <div class="qa-stats-note">Each finished puzzle shows one message at random. "Seen" and "Shared" count puzzles (one per player per board). Round 2 started on 1 Jan 2027, after round 1 got 2 shares from 386 views; "No message" counts both rounds. Some messages only show on certain days or results, so compare them loosely, and wait for 100+ "Seen" each.</div>`;
}

// "New features" table: Pokédex, gems & friend links, saved progress.
function _qaFeaturesHtml(f) {
  if (!f) return "";
  const row = (label, v, note) => `<tr><td>${label}${note ? `<div class="qa-stats-n">${note}</div>` : ""}</td><td>${v}</td></tr>`;
  return `
    <div class="qa-stats-sec">New features <span class="qa-stats-n">(since 28 Nov 2026)</span></div>
    <table class="qa-stats-tbl"><thead><tr><th>📕 Pokédex</th><th></th></tr></thead><tbody>
      ${row("Players catching Pokémon – last 7 days", f.dex_players_7d)}
      ${row("Players who've caught since launch", f.dex_players_all)}
      ${row("Winning puzzles that caught Pokémon – last 7 days", f.catch_wins_7d)}
      ${row("Players who opened their Pokédex – last 7 days", f.pokedex_opens_7d)}
      ${row("✨ Shiny Pokémon (caught 10+ times)", f.shiny, `${f.shiny_players} player${f.shiny_players === 1 ? "" : "s"}`)}
      ${row("🏆 Players with Gen I complete", f.gen1_complete)}
    </tbody></table>
    <table class="qa-stats-tbl"><thead><tr><th>💎 Sharing & gems</th><th></th></tr></thead><tbody>
      ${row("Shares – last 7 days", f.shares_7d, `${f.sharers_7d} player${f.sharers_7d === 1 ? "" : "s"}`)}
      ${row("Friends who finished from a share link", f.friend_finishes, `${f.friend_finishes_new} brand-new to the site · ${f.referrers} sharer${f.referrers === 1 ? "" : "s"} rewarded`)}
      ${row("Gems earned / spent", `${f.gems_earned} / ${f.gems_spent}`, `${f.gem_holders} player${f.gem_holders === 1 ? "" : "s"} holding gems`)}
      ${row("🛡️ Streak saves bought", f.streak_saves)}
      ${row("🎲 Pokémon rolls bought", f.rolls)}
    </tbody></table>
    <table class="qa-stats-tbl"><thead><tr><th>💾 Saved progress</th><th></th></tr></thead><tbody>
      ${row("Saved with email", f.saved_email)}
      ${row("Saved with a save code", f.saved_code)}
      ${row("Chose a public name", f.named)}
      ${row("Opted in to streak reminders", f.reminders)}
      ${row("Tapped “Not now” on the save prompt", f.prompt_snoozed)}
    </tbody></table>
    <div class="qa-stats-note">Some of these will be you testing. Early gems (before 29 Nov) came from the old share reward.</div>`;
}

function renderQaStats(s, comp, feat) {
  const el = $("#qa-stats");
  if (!el) return;
  const esc = (x) => escapeHtml(String(x));
  const months = s.months || [], ratings = s.ratings || [], pools = s.pools || [],
        retention = s.retention || [], events = s.events || {};

  // Monthly: users / completed / win% / share%
  const monthRows = months.map((m) => `<tr>
      <td>${esc(m.month)}</td><td>${m.users}</td><td>${m.completed}</td>
      <td>${_pct(m.wins, m.completed)}%</td>
      <td>${m.completers ? _pct(m.sharers, m.completers) + "%" : "–"}</td>
    </tr>`).join("");

  // Ratings: ordered easy→hard with a bar
  const rmap = {}; ratings.forEach((r) => { rmap[r.rating] = r.n; });
  const rtotal = ratings.reduce((a, r) => a + r.n, 0);
  const ratingRows = _RATING_ORDER.filter((k) => rmap[k]).map((k) => {
    const n = rmap[k], p = _pct(n, rtotal);
    return `<div class="qa-rate-row"><span class="qa-rate-lbl">${_RATING_LABEL[k]}</span>
      <span class="qa-rate-bar"><i style="width:${p}%"></i></span>
      <span class="qa-rate-num">${p}% <em>(${n})</em></span></div>`;
  }).join("");

  const poolRows = pools.map((p) => `<tr>
      <td>${p.pool === "evil" ? "Evil Dozen" : p.pool === "starter" ? "🌱 Test board" : p.pool === "gen1" ? "Gen I" : "All-gens"}</td><td>${p.users}</td>
      <td>${p.completed}</td><td>${_pct(p.wins, p.completed)}%</td>
    </tr>`).join("");

  const retRows = retention.map((r) => `<tr><td>${esc(r.bucket)}</td><td>${r.users}</td></tr>`).join("");

  const ev = (k) => (events[k] ? events[k].n : 0);
  const evU = (k) => (events[k] ? events[k].users : 0);

  el.innerHTML = `
    <div class="qa-stats-title">Usage stats</div>
    <div class="qa-stats-note">Anonymous per-device counts. This month is partial. Some activity is your own.</div>
    ${_qaCompletionsHtml(comp)}
    ${_qaFeaturesHtml(feat)}
    ${_qaNudgeHtml(_qaNudge)}
    ${_qaStarterHtml(_qaStarter)}

    <div class="qa-stats-sec">By month</div>
    <table class="qa-stats-tbl"><thead><tr>
      <th>Month</th><th>Users</th><th>Completed</th><th>Win%</th><th>Share%</th>
    </tr></thead><tbody>${monthRows || `<tr><td colspan="5">–</td></tr>`}</tbody></table>

    <div class="qa-stats-sec">Difficulty ratings ${rtotal ? `<span class="qa-stats-n">(${rtotal})</span>` : ""}</div>
    ${ratingRows || `<div class="qa-stats-loading">No ratings yet.</div>`}

    <div class="qa-stats-sec">By pool (all-time)</div>
    <table class="qa-stats-tbl"><thead><tr>
      <th>Pool</th><th>Users</th><th>Completed</th><th>Win%</th>
    </tr></thead><tbody>${poolRows || `<tr><td colspan="4">–</td></tr>`}</tbody></table>

    <div class="qa-stats-sec">Return players (distinct days completed)</div>
    <table class="qa-stats-tbl"><thead><tr><th>Days</th><th>Users</th></tr></thead>
      <tbody>${retRows || `<tr><td colspan="2">–</td></tr>`}</tbody></table>

    <div class="qa-stats-sec">Actions</div>
    <table class="qa-stats-tbl"><thead><tr><th>Event</th><th>Count</th><th>Users</th></tr></thead><tbody>
      <tr><td>↗ Shared result</td><td>${ev("share")}</td><td>${evU("share")}</td></tr>
      <tr><td>📋 Copied result</td><td>${ev("copy")}</td><td>${evU("copy")}</td></tr>
      <tr><td>🎓 Tutorial started</td><td>${ev("tutorial_start")}</td><td>${evU("tutorial_start")}</td></tr>
      <tr><td>🎓 Tutorial finished</td><td>${ev("tutorial_complete")}</td><td>${evU("tutorial_complete")}</td></tr>
    </tbody></table>
    ${_qaTutorialFunnel(evU)}`;
}

// Tutorial drop-off: people reaching each step, and how they left.
function _qaTutorialFunnel(evU) {
  const start = evU("tutorial_step_1");
  if (!start) return `<div class="qa-stats-sec">Tutorial steps</div><div class="qa-stats-loading">Step tracking started 9 Oct 2026 – no data yet.</div>`;
  const rows = TUTORIAL_STEPS.map((st, i) => {
    const n = evU(`tutorial_step_${i + 1}`);
    return `<tr><td>${i + 1}. ${st.title.replace(/<[^>]+>/g, "")}</td><td>${n}</td><td>${_pct(n, start)}%</td></tr>`;
  }).join("");
  const how = [["Tapped “Play today's puzzle” (end)", "tutorial_complete"], ["Tapped Skip", "tutorial_skip"],
               ["Left via the back/exit button", "tutorial_exit"], ["Finished the practice board", "tutorial_board_done"]]
    .map(([l, k]) => `<tr><td>${l}</td><td>${evU(k)}</td><td>${_pct(evU(k), start)}%</td></tr>`).join("");
  return `<div class="qa-stats-sec">Tutorial steps</div>
    <table class="qa-stats-tbl"><thead><tr><th>Step reached</th><th>Users</th><th>%</th></tr></thead><tbody>${rows}</tbody></table>
    <table class="qa-stats-tbl"><thead><tr><th>How they left</th><th>Users</th><th>%</th></tr></thead><tbody>${how}</tbody></table>
    <div class="qa-stats-note">Tracked since 9 Oct 2026; 3 steps (Pokédex, gems, saving) were added before the last step on 29 Nov 2026. Anyone not in “How they left” closed the page.</div>`;
}

function _qaDateLabel(d) {
  const dt = new Date(`${d}T00:00:00`);
  const label = dt.toLocaleDateString(undefined, { weekday: "short", month: "short", day: "numeric" });
  const th = _qaThemes[d];
  return th ? `${label} <span class="qa-occasion" title="${escapeHtml(th.name)}">${escapeHtml(th.emoji || "🎉")}</span>` : label;
}

function renderQaOverview() {
  const grid = $("#qa-grid");
  const rows = daily.qaOverview || [];
  const byDate = new Map();
  rows.forEach((r) => {
    if (!byDate.has(r.puzzle_date)) byDate.set(r.puzzle_date, {});
    byDate.get(r.puzzle_date)[r.pool] = r;
  });
  const cell = (r) => {
    if (!r) return `<div class="qa-cell qa-black"></div>`;
    const poolLbl = r.pool === "gen1" ? "Gen I" : "All gens";
    const label = r.status === "black" ? "–" : (r.difficulty || "");
    // Blue = tap to test; green/red = tap to view the board (read-only).
    const click = r.status !== "black"
      ? ` data-qa-date="${r.puzzle_date}" data-qa-pool="${r.pool}" role="button" tabindex="0"` : "";
    return `<div class="qa-cell qa-${r.status}"${click}>`
      + `<span class="qa-cell-pool">${poolLbl}</span><span class="qa-cell-diff">${escapeHtml(label)}</span></div>`;
  };
  const dates = [...byDate.keys()].sort().reverse(); // furthest-ahead first
  const blues = rows.filter((r) => r.status === "blue").length;
  _qaBadge("qa-badge-boards", blues);
  const sub = $(".qa-sec-sub");
  if (sub) sub.textContent = blues
    ? `${blues} board${blues === 1 ? "" : "s"} to test – tap a blue box to start (or a green/red box to view it).`
    : "All tested. Tap any green/red box to view that board.";
  grid.innerHTML = dates.map((d) => {
    const g = byDate.get(d);
    return `<div class="qa-row"><div class="qa-date">${_qaDateLabel(d)}</div>${cell(g.gen1)}${cell(g.mixed)}</div>`;
  }).join("");
  grid.querySelectorAll(".qa-cell[data-qa-date]").forEach((c) => {
    const isBlue = c.classList.contains("qa-blue");
    const go = () => isBlue
      ? startQaSequence(c.dataset.qaDate, c.dataset.qaPool)   // test run
      : viewQaBoard(c.dataset.qaDate, c.dataset.qaPool);      // read-only view
    c.addEventListener("click", go);
    c.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  });
}

// Read-only view of an already-tested board: load it, reveal every tile and
// show what each clue meant. Reached by tapping a green/red cell in the overview.
async function viewQaBoard(date, pool) {
  try {
    const { data, error } = await sb.rpc("get_daily_qa", { p_date: date, p_pool: pool });
    if (error) throw error;
    const row = data && data[0];
    if (!row) { toast(`No board found for ${date} (${pool}).`); return; }
    _dailyReset();
    daily.qa = true; daily.qaView = true;
    daily.pool = pool; daily.date = date; daily.bluesTotal = 9;
    daily.sealed = row.sealed || null;
    try { daily.key = _dailyUnseal(daily.sealed); } catch (e) { console.error(e); daily.key = null; }
    daily.clues = daily.key ? _dailyStripClues(daily.key.k) : [];
    daily.tiles = (row.tiles || []).slice().sort((a, b) => a.position - b.position);
    daily.sig = _dailySig(daily.tiles, daily.clues);
    // fully-revealed solution view
    const colourAt = (p) => (daily.key && daily.key.c && daily.key.c[String(p)]) || "neutral";
    daily.solution = daily.tiles.map((t) => ({ ...t, colour: colourAt(t.position) }));
    daily.solutionClues = daily.key ? daily.key.k : null;
    daily.tiles.forEach((t) => { daily.revealed[t.position] = colourAt(t.position); });
    daily.bluesFound = 9;
    daily.finished = true; daily.outcome = "view"; daily.timerOn = false;
    try { history.replaceState(null, "", `${window.location.pathname}?qa=${encodeURIComponent(qaSecret || "1")}`); } catch {}
    showScreen("daily");
    renderDaily();
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't load the board.");
  }
}

// Tapping a blue board starts a run through all blue boards (date order),
// beginning at the one tapped; finishing the last returns to the overview.
async function startQaSequence(date, pool) {
  const blues = (daily.qaOverview || []).filter((r) => r.status === "blue")
    .map((r) => ({ date: r.puzzle_date, pool: r.pool }));
  let idx = blues.findIndex((b) => b.date === date && b.pool === pool);
  if (idx < 0) { blues.unshift({ date, pool }); idx = 0; }
  if (pool === "evil") { // run through the untested evil boards instead
    blues.length = 0;
    _qaEvil.filter((b) => b.status === "blue").forEach((b) => blues.push({ date: b.date, pool }));
    idx = Math.max(0, blues.findIndex((b) => b.date === date));
  }
  daily.qaQueue = blues;
  daily.qaIndex = idx;
  await qaLoadCurrent();
}

async function qaLoadCurrent() {
  if (daily.qaIndex >= daily.qaQueue.length) { await showQaOverview(); return; }
  const item = daily.qaQueue[daily.qaIndex];
  await startQaBoard(item.date, item.pool);
}

async function startQaBoard(date, pool) {
  try {
    let tiles = null, sealed = null;
    const { data, error } = await sb.rpc("get_daily_qa", { p_date: date, p_pool: pool });
    if (error) throw error;
    const row = data && data[0];
    if (!row) { toast(`No board found for ${date} (${pool}).`); daily.qaIndex++; return qaLoadCurrent(); }
    tiles = (row.tiles || []).slice().sort((a, b) => a.position - b.position);
    sealed = row.sealed || null;

    _dailyReset();
    daily.qa = true;
    daily.pool = pool;
    daily.date = date;
    daily.bluesTotal = 9;
    if (sealed) {
      daily.sealed = sealed;
      try { daily.key = _dailyUnseal(sealed); } catch (e) { console.error(e); daily.key = null; }
    }
    daily.clues = daily.key ? _dailyStripClues(daily.key.k) : [];
    daily.tiles = tiles;
    daily.sig = _dailySig(daily.tiles, daily.clues);
    setRoomPill(null);
    try { history.replaceState(null, "", `${window.location.pathname}?qa=${encodeURIComponent(qaSecret || "1")}`); } catch {} // keep QA mode on refresh
    daily.startedAt = Date.now();
    daily.elapsedMs = 0; daily.runningSince = Date.now(); daily.timerOn = true;
    showScreen("daily");
    renderDaily();
  } catch (err) {
    console.error(err);
    toast(err.message || "Couldn't load the QA board.");
  }
}

// Re-entrancy guard: the save buttons fire an async RPC. Without this, a slow
// save + an impatient second tap would run save-and-advance twice, skipping a
// board (it never gets its feedback) and jumping two ahead. We also NEVER
// advance when the save failed, so feedback is never silently dropped.
let _qaSaving = false;
function _qaSetSaving(on) {
  const n = $("#qa-next-btn"), h = $("#qa-home-btn");
  [n, h].forEach((b) => { if (b) b.disabled = on; });
  if (n) {
    if (on) { n.dataset.label = n.innerHTML; n.textContent = "Saving…"; }
    else if (n.dataset.label) { n.innerHTML = n.dataset.label; }
  }
}
// Submit the CURRENT board's feedback. Captures date/pool up front so it always
// targets the board on screen. Returns true on success.
async function _qaSubmitCurrent() {
  const note = ($("#qa-note") ? $("#qa-note").value : "").trim();
  const date = daily.date, pool = daily.pool;
  try {
    await sb.rpc("submit_daily_feedback", {
      p_date: date, p_pool: pool, p_rating: daily.rating || null, p_note: note,
      p_outcome: daily.outcome || null, p_mistakes: daily.mistakes,
      p_hints: daily.hintsUsed, p_duration: dailyElapsedSecs(), p_secret: qaSecret,
    });
    return true;
  } catch (err) { console.error(err); return false; }
}

async function qaSaveAndAdvance() {
  if (_qaSaving) return;                 // ignore double-taps while a save is in flight
  _qaSaving = true; _qaSetSaving(true);
  const ok = await _qaSubmitCurrent();
  _qaSaving = false; _qaSetSaving(false);
  if (!ok) { toast("Couldn't save – check your connection and try again."); return; }
  toast("Feedback saved.");
  daily.qaIndex++;
  await qaLoadCurrent();
}

// Save the current board's feedback, then return to the overview (only if saved).
async function qaSaveAndBackToOverview() {
  if (_qaSaving) return;
  _qaSaving = true; _qaSetSaving(true);
  const ok = await _qaSubmitCurrent();
  _qaSaving = false; _qaSetSaving(false);
  if (!ok) { toast("Couldn't save – check your connection and try again."); return; }
  toast("Feedback saved.");
  await showQaOverview();
}

function _clueChip(c, idx, kind) {
  // Note: c.cat (difficulty 1-5) is a back-end categorisation only – not shown.
  // `kind` is "b" (base clue) or "h" (revealed hint); base clues carry a colour
  // dot matching the tile-marking palette. Tapping a chip greys it out (a
  // personal "I've got this one" toggle) – see the delegated handler below.
  const id = `${kind}${idx}`;
  const done = daily.clueDone[id] ? " is-done" : "";
  const colour = kind === "b" ? DAILY_CLUE_COLORS[idx % DAILY_CLUE_COLORS.length] : null;
  const dot = colour ? `<span class="dc-dot" style="background:${colour}"></span>` : "";
  const anti = c.anti ? " daily-anti" : "";
  // The × number, optionally overridden by the player's own "still to find" count
  // (set by holding the chip). When reduced, the original is struck through.
  const left = daily.clueLeft[id];
  let num;
  if (c.anti) num = "× 0";
  else if (kind === "b" && typeof left === "number" && left !== c.number)
    num = `<s>× ${c.number}</s> <span class="dc-left">${left} left</span>`;
  else num = `× ${c.number}`;
  return `<div class="daily-clue${anti}${done}" data-clue-id="${id}" data-clue-num="${c.number}" data-clue-kind="${kind}" role="button" tabindex="0">`
    + `${dot}<span class="dc-word">${escapeHtml(c.word)}</span><span class="dc-num">${num}</span></div>`;
}

function renderDaily() {
  _ensureDailyTheme();
  _renderDailyThemeBanner();
  _applySeasonalEffect();
  const poolLabel = _isStarter() ? "Test board" : _isEvil() ? _evilTitle() : daily.pool === "gen1" ? "Gen I" : "All generations";
  const diff = dailyDifficulty(daily.clues);
  // Un-hide the play elements in case a prior view hid them.
  ["#daily-statbar", "#daily-clues", "#daily-board"].forEach((sel) => {
    const n = $(sel); if (n) n.classList.remove("hidden");
  });
  const hRow = document.querySelector(".daily-hint-row"); if (hRow) hRow.classList.remove("hidden");
  const catchNote = $("#daily-catch-note");
  if (catchNote) catchNote.classList.toggle("hidden", !!(daily.practice || daily.qa || daily.qaView || daily.finished));
  if (daily.qaView) {
    $("#daily-play-title").innerHTML =
      `Viewing · ${poolLabel} <span class="daily-diff diff-${diff.cls}">${diff.label}</span>`;
    $("#daily-play-sub").textContent = `${_isEvil() ? "" : `${daily.date} – `}read-only preview.`;
  } else if (daily.qa) {
    $("#daily-play-title").innerHTML =
      `QA ${daily.qaIndex + 1}/${daily.qaQueue.length} · ${poolLabel} `
      + `<span class="daily-diff diff-${diff.cls}">${diff.label}</span>`;
    $("#daily-play-sub").textContent = `${_isEvil() ? "" : `${daily.date} – `}play it, then rate it.`;
  } else {
    $("#daily-play-title").innerHTML = daily.practice
      ? `Test game <span class="daily-diff diff-example">Example</span>`
      : `${_isStarter() ? "🌱" : _isEvil() ? "😈" : "Daily puzzle –"} ${poolLabel} <span class="daily-diff diff-${diff.cls}">${diff.label}</span>`;
    $("#daily-play-sub").textContent = daily.practice
      ? `A quick example to learn the ropes – nothing here is saved or shared.`
      : (daily.date ? `Find all 9 blue Pokémon. 5 strikes and you're out.` : "");
  }
  // Tutorial affordance: the "play the tutorial" button shows on the real puzzle
  // only (not during the tutorial itself, QA, or once finished).
  const tutRow = $("#daily-tutorial-row");
  if (tutRow) tutRow.classList.toggle("hidden", daily.practice || daily.qa || daily.finished);
  const qaBack = $("#daily-qa-back");
  if (qaBack) qaBack.classList.toggle("hidden", !daily.qa); // "← QA overview" only in QA mode

  // Stat bar
  const time = fmtClock(dailyElapsedSecs());
  $("#daily-statbar").innerHTML =
    `<span>🔵 <strong>${daily.bluesFound}</strong>/9 found</span>` +
    `<span>✗ <strong>${daily.mistakes}</strong>/${daily.maxMistakes} strikes</span>` +
    `<span>💡 <strong>${daily.hintsUsed}</strong> hints</span>` +
    `<span>⏱ <strong id="daily-timer">${time}</strong></span>`;

  // Clues (base + revealed hints)
  const cluesHtml = daily.clues.map((c, i) => _clueChip(c, i, "b")).join("");
  const hintsHtml = daily.revealedHints.length
    ? `<div class="daily-hints-label">Extra clues</div>`
      + daily.revealedHints.map((c, j) => _clueChip(c, j, "h")).join("")
    : "";
  const cluesEl = $("#daily-clues");
  cluesEl.innerHTML = cluesHtml + hintsHtml;
  if (!cluesEl._noteWired) {
    cluesEl._noteWired = true;
    // Tap a clue to grey it out ("got this one"); press & hold a BASE clue to
    // set how many of its tiles you still have to find (0..number).
    const toggleDone = (chip) => {
      if (!chip || daily.finished) return;
      const id = chip.dataset.clueId;
      if (daily.clueDone[id]) delete daily.clueDone[id]; else daily.clueDone[id] = true;
      chip.classList.toggle("is-done");
      _saveDailyProgress();
    };
    let lpTimer = null, longFired = false, sx = 0, sy = 0;
    const cancelLP = () => { if (lpTimer) { clearTimeout(lpTimer); lpTimer = null; } };
    cluesEl.addEventListener("pointerdown", (e) => {
      const chip = e.target.closest(".daily-clue");
      if (!chip || daily.finished) return;
      if (e.pointerType === "mouse" && e.button !== 0) return;
      longFired = false; sx = e.clientX; sy = e.clientY;
      const num = Number(chip.dataset.clueNum);
      if (chip.dataset.clueKind === "b" && num > 0) {
        lpTimer = setTimeout(() => { longFired = true; openClueCountPalette(chip); }, 420);
      }
    });
    cluesEl.addEventListener("pointermove", (e) => {
      if (lpTimer && (Math.abs(e.clientX - sx) > 12 || Math.abs(e.clientY - sy) > 12)) cancelLP();
    });
    cluesEl.addEventListener("pointerup", cancelLP);
    cluesEl.addEventListener("pointercancel", cancelLP);
    cluesEl.addEventListener("pointerleave", cancelLP);
    cluesEl.addEventListener("contextmenu", (e) => {
      const chip = e.target.closest(".daily-clue");
      if (chip && chip.dataset.clueKind === "b" && !daily.finished) { e.preventDefault(); openClueCountPalette(chip); }
    });
    cluesEl.addEventListener("click", (e) => {
      if (longFired) { longFired = false; return; } // long-press already handled
      toggleDone(e.target.closest(".daily-clue"));
    });
    cluesEl.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggleDone(e.target.closest(".daily-clue")); }
    });
  }

  // Hint button – extra clues are now unlimited and chosen to match the tiles
  // you still have left, so it stays available until no helpful clue remains.
  const hintBtn = $("#daily-hint-btn");
  hintBtn.textContent = daily.hintsUsed
    ? `💡 Reveal another clue (${daily.hintsUsed} shown)`
    : `💡 Reveal an extra clue`;
  hintBtn.disabled = daily.finished || daily.noMoreHints;
  hintBtn.classList.toggle("hidden", daily.finished);

  // Board
  renderDailyBoard();

  // Result
  const result = $("#daily-result");
  if (daily.finished) { result.classList.remove("hidden"); renderDailyResult(); }
  else result.classList.add("hidden");
}

function dailyMakeTile(tile) {
  const el = document.createElement("div");
  el.className = "tile";
  const colour = daily.revealed[tile.position] || (daily.finished && daily.solution
    ? (daily.solution.find((s) => s.position === tile.position) || {}).colour : null);
  const revealedByPlayer = !!daily.revealed[tile.position];
  if (colour) { el.classList.add("revealed"); el.dataset.colour = colour; }
  if (daily.finished && colour && !revealedByPlayer) el.classList.add("daily-unpicked");

  const clickable = !daily.finished && !daily.revealed[tile.position];
  if (!clickable && !colour) el.classList.add("locked");

  const art = tile.sprite_url || (tile.pokemon_id ? `${ART_BASE}/${tile.pokemon_id}.png` : "");
  const fallback = tile.pokemon_id ? `${SPRITE_BASE}/${tile.pokemon_id}.png` : "";
  el.innerHTML = `
    <div class="tile-img-wrap"><img src="${art}" alt="${escapeHtml(tile.name)}" decoding="async" ${fallback ? `onerror="this.onerror=null;this.src='${fallback}'"` : ""} /></div>
    <div class="tile-name">${escapeHtml(tile.name)}</div>`;
  // April Fools "Ditto Day": these tiles are Ditto in disguise.
  if (daily.theme && Array.isArray(daily.theme.ditto) && daily.theme.ditto.includes(tile.position)) {
    el.classList.add("tile-ditto");
    const w = el.querySelector(".tile-img-wrap");
    if (w) w.insertAdjacentHTML("beforeend", DITTO_FACE_SVG);
  }

  // Colour pencil-marks (the player's own scratch notes) – only while the tile
  // is still in play; once revealed/finished the real colour takes over.
  if (clickable) _renderTileNotes(el, tile.position);

  if (clickable) {
    // Short tap reveals; long-press (or right-click) opens the colour palette.
    // A long-press must NOT also reveal, so we swallow the trailing click.
    let lpTimer = null, longFired = false, sx = 0, sy = 0;
    const cancelLP = () => { if (lpTimer) { clearTimeout(lpTimer); lpTimer = null; } };
    el.addEventListener("pointerdown", (e) => {
      if (e.pointerType === "mouse" && e.button !== 0) return;
      longFired = false; sx = e.clientX; sy = e.clientY;
      lpTimer = setTimeout(() => { longFired = true; openNotePalette(tile.position, el); }, 420);
    });
    el.addEventListener("pointermove", (e) => {
      if (lpTimer && (Math.abs(e.clientX - sx) > 12 || Math.abs(e.clientY - sy) > 12)) cancelLP();
    });
    el.addEventListener("pointerup", cancelLP);
    el.addEventListener("pointercancel", cancelLP);
    el.addEventListener("pointerleave", cancelLP);
    el.addEventListener("contextmenu", (e) => { e.preventDefault(); openNotePalette(tile.position, el); });
    el.addEventListener("click", () => {
      if (longFired) { longFired = false; return; } // long-press already handled
      dailyRevealTile(tile.position);
    });
  }
  return el;
}

// Draw the little coloured corner triangles for whichever clues the player has
// pencilled onto this tile. Each clue colour has a fixed corner so a given
// colour always sits in the same spot across the board.
function _renderTileNotes(el, position) {
  const existing = el.querySelector(".tile-notes");
  if (existing) existing.remove();
  const marks = daily.notes[position] || [];
  if (!marks.length) return;
  const wrap = document.createElement("div");
  wrap.className = "tile-notes";
  marks.slice().sort((a, b) => a - b).forEach((ci) => {
    const m = document.createElement("span");
    m.className = `note-mark note-slot-${ci % 5}`;
    m.style.setProperty("--nc", DAILY_CLUE_COLORS[ci % DAILY_CLUE_COLORS.length]);
    wrap.appendChild(m);
  });
  el.appendChild(wrap);
}

// The floating colour-palette popover (one shared element). Long-pressing a tile
// opens it beside that tile; tapping a swatch toggles that clue-colour note.
let _notePaletteEl = null, _notePalettePos = null;
function _closeNotePalette() {
  if (_notePaletteEl) { _notePaletteEl.remove(); _notePaletteEl = null; }
  _notePalettePos = null;
  document.removeEventListener("pointerdown", _notePaletteOutside, true);
}
function _notePaletteOutside(e) {
  if (_notePaletteEl && !_notePaletteEl.contains(e.target)) _closeNotePalette();
}
function openNotePalette(position, tileEl) {
  if (daily.finished || daily.revealed[position]) return;
  _closeNotePalette();
  _notePalettePos = position;
  const pal = document.createElement("div");
  pal.className = "note-palette";
  const marks = daily.notes[position] || [];
  // A "clear" swatch, then one swatch per base clue colour.
  const clear = document.createElement("button");
  clear.className = "note-swatch note-clear"; clear.type = "button";
  clear.setAttribute("aria-label", "Clear marks");
  clear.addEventListener("click", () => {
    delete daily.notes[position];
    _renderTileNotes(tileEl, position); _saveDailyProgress(); _closeNotePalette();
  });
  pal.appendChild(clear);
  for (let i = 0; i < daily.clues.length; i++) {
    const sw = document.createElement("button");
    sw.type = "button"; sw.className = "note-swatch";
    sw.style.background = DAILY_CLUE_COLORS[i % DAILY_CLUE_COLORS.length];
    if (marks.includes(i)) sw.classList.add("is-on");
    sw.setAttribute("aria-label", `Clue ${i + 1}`);
    sw.addEventListener("click", () => {
      const cur = daily.notes[position] || [];
      const at = cur.indexOf(i);
      if (at >= 0) cur.splice(at, 1); else cur.push(i);
      if (cur.length) daily.notes[position] = cur; else delete daily.notes[position];
      sw.classList.toggle("is-on");
      _renderTileNotes(tileEl, position); _saveDailyProgress();
    });
    pal.appendChild(sw);
  }
  document.body.appendChild(pal);
  _notePaletteEl = pal;
  // Position beside the tile (to the right if it fits, else the left).
  const r = tileEl.getBoundingClientRect();
  const pr = pal.getBoundingClientRect();
  const sxo = window.scrollX, syo = window.scrollY;
  let left = r.right + sxo + 8;
  if (r.right + pr.width + 8 > window.innerWidth) left = r.left + sxo - pr.width - 8;
  let top = r.top + syo + (r.height - pr.height) / 2;
  top = Math.max(syo + 8, Math.min(top, syo + window.innerHeight - pr.height - 8));
  pal.style.left = `${Math.max(sxo + 4, left)}px`;
  pal.style.top = `${top}px`;
  setTimeout(() => document.addEventListener("pointerdown", _notePaletteOutside, true), 0);
}

// Press & hold a base clue to set how many of its tiles are still to find.
function openClueCountPalette(chip) {
  if (daily.finished) return;
  _closeNotePalette();
  const id = chip.dataset.clueId;
  const number = Number(chip.dataset.clueNum);
  const cur = (typeof daily.clueLeft[id] === "number") ? daily.clueLeft[id] : number;
  const pal = document.createElement("div");
  pal.className = "note-palette clue-count-palette";
  pal.innerHTML = `<div class="ccp-label">Still to find</div>`;
  const rowEl = document.createElement("div"); rowEl.className = "ccp-row";
  for (let k = 0; k <= number; k++) {
    const btn = document.createElement("button");
    btn.type = "button"; btn.className = "ccp-btn" + (k === cur ? " is-on" : "");
    btn.textContent = String(k);
    btn.addEventListener("click", () => {
      if (k === number) delete daily.clueLeft[id]; else daily.clueLeft[id] = k;
      renderDaily();           // re-render chips with the new count (also closes this)
      _saveDailyProgress();
    });
    rowEl.appendChild(btn);
  }
  pal.appendChild(rowEl);
  document.body.appendChild(pal);
  _notePaletteEl = pal;
  const r = chip.getBoundingClientRect();
  const pr = pal.getBoundingClientRect();
  const sxo = window.scrollX, syo = window.scrollY;
  let top = r.bottom + syo + 6;
  if (r.bottom + pr.height + 6 > window.innerHeight) top = r.top + syo - pr.height - 6;
  let leftpx = Math.max(sxo + 4, Math.min(r.left + sxo, sxo + window.innerWidth - pr.width - 4));
  pal.style.left = `${leftpx}px`; pal.style.top = `${Math.max(syo + 4, top)}px`;
  setTimeout(() => document.addEventListener("pointerdown", _notePaletteOutside, true), 0);
}

function renderDailyBoard() {
  _closeNotePalette();
  const board = $("#daily-board");
  board.innerHTML = "";
  daily.tiles.forEach((t) => board.appendChild(dailyMakeTile(t)));
  _fitBoardNames(board);
}

let _dailyRevealBusy = false;
async function dailyRevealTile(position) {
  if (daily.finished || daily.revealed[position] || _dailyRevealBusy) return;
  _dailyRevealBusy = true;
  try {
    let colour;
    if (daily.key) {
      // Offline: colour comes from the unsealed key – no network.
      colour = (daily.key.c && daily.key.c[String(position)]) || "neutral";
    } else {
      const { data, error } = await sb.rpc("daily_reveal", {
        p_date: daily.date, p_pool: daily.pool, p_position: position,
      });
      if (error) throw error;
      colour = data;
    }
    daily.revealed[position] = colour;
    const tile = daily.tiles.find((t) => t.position === position);
    daily.taps.push({ position, name: tile ? tile.name : null, colour });
    tutorialOnReveal(colour); // advance the interactive tutorial step on a correct tap

    if (colour === "assassin") {
      playSound("assassin");
      renderDaily();
      dailyFinish("assassin");
    } else if (colour === "blue") {
      daily.bluesFound += 1;
      playSound("correct");
      if (daily.bluesFound >= daily.bluesTotal) { renderDaily(); dailyFinish("win"); }
      else renderDaily();
    } else {
      daily.mistakes += 1;
      playSound("wrong");
      if (daily.mistakes >= daily.maxMistakes) { renderDaily(); dailyFinish("lose"); }
      else renderDaily();
    }
    _saveDailyProgress();
  } catch (err) {
    console.error(err);
    toast("Couldn't reveal that tile.");
  } finally {
    _dailyRevealBusy = false;
  }
}

async function dailyRequestHint() {
  if (daily.finished || daily.noMoreHints) return;
  // Offline: pick the next helpful hint locally from the unsealed key.
  if (daily.key) {
    const h = _dailyNextHintLocal();
    if (!h) { daily.noMoreHints = true; toast("No more helpful clues right now."); renderDaily(); _saveDailyProgress(); return; }
    daily.revealedHints.push(h);
    daily.shownHintIdx.push(h.idx);
    daily.hintsUsed += 1;
    renderDaily();
    _saveDailyProgress();
    return;
  }
  // Online: ask the server for the next clue that helps with a tile we HAVEN'T
  // revealed yet. It picks from clues covering the most still-missing blues, so
  // late-game hints naturally narrow to the specific tiles left.
  const revealed = Object.keys(daily.revealed).map(Number);
  try {
    const { data, error } = await sb.rpc("daily_hint_next", {
      p_date: daily.date, p_pool: daily.pool,
      p_revealed: revealed, p_shown: daily.shownHintIdx,
    });
    if (error) throw error;
    if (!data) { daily.noMoreHints = true; toast("No more helpful clues right now."); renderDaily(); _saveDailyProgress(); return; }
    daily.revealedHints.push(data);
    if (typeof data.idx === "number") daily.shownHintIdx.push(data.idx);
    daily.hintsUsed += 1;
    renderDaily();
    _saveDailyProgress();
  } catch (err) {
    // Fallback for older puzzles/DBs without the conditional-hint RPC: serve
    // the flat hint list by index (old behaviour, capped at 3).
    console.error(err);
    try {
      if (daily.hintsUsed >= 3) { daily.noMoreHints = true; renderDaily(); _saveDailyProgress(); return; }
      const { data, error } = await sb.rpc("daily_hint", {
        p_date: daily.date, p_pool: daily.pool, p_index: daily.hintsUsed,
      });
      if (error) throw error;
      if (!data) { daily.noMoreHints = true; toast("No more extra clues for this puzzle."); renderDaily(); _saveDailyProgress(); return; }
      daily.revealedHints.push(data);
      daily.hintsUsed += 1;
      renderDaily();
      _saveDailyProgress();
    } catch (err2) {
      console.error(err2);
      toast("Couldn't get an extra clue.");
    }
  }
}

async function dailyFinish(outcome) {
  if (daily.practice) logDailyEvent("tutorial_board_done");
  endCoach(); // clear any tutorial overlay if the practice board is completed
  // Freeze the timer at the current active time before anything else reads it.
  const duration = dailyElapsedMs();
  daily.elapsedMs = duration; daily.runningSince = null; daily.timerOn = false;
  daily.finished = true;
  daily.outcome = outcome;
  if (outcome === "win") playSound("win");
  else if (outcome === "lose") playSound("lose");
  if (daily.key) {
    // Offline: build the full reveal from the unsealed key – no network.
    daily.solution = daily.tiles.map((t) => ({
      ...t, colour: (daily.key.c && daily.key.c[String(t.position)]) || "neutral",
    }));
    daily.solutionClues = daily.key.k || null;
  } else {
    try {
      const { data, error } = await sb.rpc("daily_solution", { p_date: daily.date, p_pool: daily.pool });
      if (!error && data) {
        // New shape: { tiles, clues (with targets) }. Old shape: a bare tiles array.
        if (Array.isArray(data)) { daily.solution = data; daily.solutionClues = null; }
        else { daily.solution = data.tiles || []; daily.solutionClues = data.clues || null; }
      }
    } catch (err) { console.error(err); }
  }
  // Log the finished attempt (best-effort).
  if (daily.attemptId) {
    try {
      await sb.rpc("daily_finish_attempt", {
        p_id: daily.attemptId, p_outcome: outcome, p_blues: daily.bluesFound,
        p_mistakes: daily.mistakes, p_hints: daily.hintsUsed, p_duration: duration,
        p_taps: daily.taps,
      });
    } catch (err) { console.error(err); }
    if (outcome === "win" && !daily.practice && !daily.qa) {
      try {
        const { data } = await sb.rpc("daily_record_catches", { p_id: daily.attemptId, p_hinted: _dailyHintedNames() });
        daily.newCatches = Array.isArray(data) ? data : [];
        _pokedexCache = null;
      } catch (err) { console.error(err); }
    }
    if (outcome === "win" && _isEvil() && !daily.qa) daily.evilGems = await _claimEvil(daily.attemptId);
    if (!daily.practice && !daily.qa && !_isBonus()) _creditReferrer();
  }
  _updateDailyStreak();  // bump this pool's day streak (once per date)
  _saveDailyProgress();  // remember completion on this device
  renderDaily();
  // Pop the share card (Clues-by-Sam style) for real solves – but not for the
  // tutorial, QA runs, or a read-only board preview.
  if (!daily.practice && !daily.qa && !daily.qaView && !_isStarter()) {
    setTimeout(openDailyShareModal, 550); // let the last reveal animation land
  }
}

// The "What each clue meant" box: a row per base clue, then a row for each
// EXTRA CLUE the player revealed (with the tile it pointed to, and a why-line
// where the data carries one). Shared by the normal and tutorial finish screens.
function _dailyAnswersBox() {
  if (!daily.solutionClues || !daily.solution) return "";
  const nameAt = {};
  daily.solution.forEach((t) => (nameAt[t.position] = t.name));
  const row = (word, numTxt, names, explain, extraClass) =>
    `<div class="daily-answer-row${extraClass || ""}"><div class="da-line">`
    + `<span class="da-clue">${escapeHtml(word)}${numTxt ? ` <span class="da-num">${numTxt}</span>` : ""}</span>`
    + `<span class="da-names">${names}</span></div>`
    + (explain ? `<div class="da-why">${escapeHtml(explain)}</div>` : "") + `</div>`;

  const clueRows = daily.solutionClues.map((c) => {
    const num = c.anti ? "× 0" : `× ${c.number}`;
    const names = c.anti ? "anti-clue – none of your Pokémon"
      : (c.t || []).map((p) => escapeHtml(nameAt[p] || "?")).join(", ");
    return row(c.word, num, names, c.explain, "");
  }).join("");

  // Extra clues the player actually revealed. Prefer the full hint objects from
  // the unsealed key (they carry the target tile + any why-line); fall back to
  // whatever was shown mid-game.
  const keyHints = (daily.key && daily.key.h) || [];
  const revealed = (daily.shownHintIdx && daily.shownHintIdx.length)
    ? daily.shownHintIdx.map((i) => keyHints[i]).filter(Boolean)
    : (daily.revealedHints || []);
  let hintRows = "";
  if (revealed.length) {
    const rows = revealed.map((h) => {
      const names = (h.t || []).map((p) => escapeHtml(nameAt[p] || "?")).join(", ");
      return row(`💡 ${h.word}`, "", names, h.explain, " da-hint-row");
    }).join("");
    hintRows = `<div class="daily-answers-sublabel">Extra clues you revealed</div>${rows}`;
  }
  return `<div class="daily-answers"><div class="daily-answers-label">What each clue meant</div>${clueRows}${hintRows}</div>`;
}

function renderDailyResult() {
  const el = $("#daily-result");
  const time = fmtClock(dailyElapsedSecs());
  let title;
  if (daily.outcome === "win") title = `Solved it! 9/9 🎉`;
  else if (daily.outcome === "assassin") title = `💀 You hit the assassin!`;
  else title = `Out of guesses – ${daily.bluesFound}/9 found`;

  const answersHtml = _dailyAnswersBox();

  // Read-only QA view (tapped a green/red cell): just the revealed board + what
  // each clue meant, and a button back to the overview. No rating form.
  if (daily.qaView) {
    el.innerHTML = `
      <div class="daily-result-title">Board preview</div>
      <div class="daily-result-line">${_isEvil() ? _evilTitle() : `${daily.pool === "gen1" ? "Gen I" : "All-gens"} · ${daily.date}`}</div>
      ${answersHtml}
      <div class="daily-result-btns">
        <button class="btn btn-primary" id="qa-back-btn">← Back to QA overview</button>
      </div>`;
    $("#qa-back-btn").addEventListener("click", () => showQaOverview());
    return;
  }

  // QA finish: show the outcome + answers, then a rating + note form. Saving
  // writes to daily_feedback and advances to the next board in the batch.
  if (daily.qa) {
    const ratings = [
      ["way_too_easy", "Way too easy"], ["slightly_easy", "Slightly easy"],
      ["just_right", "Just right"], ["slightly_hard", "Slightly hard"],
      ["way_too_hard", "Way too hard"],
    ];
    const rateBtns = ratings
      .map(([v, label]) => `<button class="btn btn-ghost btn-mini daily-rate ${daily.rating === v ? "chosen" : ""}" data-rate="${v}">${label}</button>`)
      .join("");
    const last = daily.qaIndex >= daily.qaQueue.length - 1;
    el.innerHTML = `
      <div class="daily-result-title">${title}</div>
      <div class="daily-result-line">🔵 ${daily.bluesFound}/9 · ✗ ${daily.mistakes} strikes · 💡 ${daily.hintsUsed} hints · ⏱ ${time}</div>
      ${answersHtml}
      <div class="daily-rate-label">How was the difficulty?</div>
      <div class="daily-rate-row">${rateBtns}</div>
      <textarea id="qa-note" class="qa-note" rows="3" placeholder="Notes for this board (bad clue, ambiguity, typo, too easy/hard…) – optional"></textarea>
      <div class="daily-result-btns">
        <button class="btn btn-primary" id="qa-next-btn">${last ? "Save &amp; finish" : "Save &amp; next board →"}</button>
        <button class="btn btn-ghost" id="qa-home-btn">Save &amp; back to overview</button>
      </div>`;
    $all(".daily-rate", el).forEach((b) => b.addEventListener("click", () => {
      daily.rating = b.dataset.rate;
      $all(".daily-rate", el).forEach((x) => x.classList.toggle("chosen", x.dataset.rate === daily.rating));
    }));
    $("#qa-next-btn").addEventListener("click", () => qaSaveAndAdvance());
    $("#qa-home-btn").addEventListener("click", () => qaSaveAndBackToOverview());
    return;
  }

  // Tutorial finish: no score sharing, no difficulty rating, no caching –
  // just congratulate and point them at today's real puzzles.
  if (daily.practice) {
    const won = daily.outcome === "win";
    el.innerHTML = `
      <div class="daily-result-title">${won ? "Nice – you've got it! 🎉" : "Good try – that's the idea!"}</div>
      <div class="daily-result-line">That was just practice. Ready for today's puzzle?</div>
      ${answersHtml}
      <div class="daily-result-btns">
        <button class="btn btn-primary" id="daily-go-gen1">Play today's Gen I puzzle</button>
        <button class="btn btn-primary" id="daily-go-mixed">Play today's all-gens puzzle</button>
        <button class="btn btn-ghost" id="daily-home-btn">Home</button>
      </div>`;
    $("#daily-go-gen1").addEventListener("click", () => startDaily("gen1"));
    $("#daily-go-mixed").addEventListener("click", () => startDaily("mixed"));
    $("#daily-home-btn").addEventListener("click", () => { clearDailyUrl(); showScreen("landing"); });
    return;
  }

  // Easy first board: skip ratings and sharing, and lead straight on to a daily.
  if (_isStarter()) {
    const won = daily.outcome === "win", nc = (won && daily.newCatches) || [];
    const dow = new Date().getDay(), tier = ["Evil", "Easy", "Medium", "Challenging", "Hard", "Hard", "Brutal"][dow];
    el.innerHTML = `
      <div class="daily-result-title">${won ? "You've got it! 9/9 🎉" : `Good try – ${daily.bluesFound}/9 found`}</div>
      <div class="daily-result-line">✗ ${daily.mistakes} strikes · 💡 ${daily.hintsUsed} hints · ⏱ ${time}</div>
      ${nc.length ? `<div class="daily-streak">📕 You caught ${nc.length} Pokémon for your Pokédex!</div>` : ""}
      <p class="starter-next">${won ? "That was the test board – now you're ready for the daily puzzle!" : "That's what the test board is for! Have a look at what each clue meant below, then take on the daily puzzle."}
        There are two new ones every day. They start easy on Mondays and get harder through the week, so today's are <strong>${tier}</strong>.</p>
      ${_weekLadderHtml()}
      <div class="daily-result-btns">
        <button class="btn btn-primary" id="starter-gen1">Play today's Gen I puzzle</button>
        <button class="btn btn-primary" id="starter-mixed">Play today's All-gens puzzle</button>
        <button class="btn btn-ghost" id="starter-home">Home</button>
      </div>
      ${answersHtml}`;
    $("#starter-gen1").addEventListener("click", () => startDaily("gen1"));
    $("#starter-mixed").addEventListener("click", () => startDaily("mixed"));
    $("#starter-home").addEventListener("click", () => { clearDailyUrl(); showScreen("landing"); });
    return;
  }

  const ratings = [
    ["way_too_easy", "Way too easy"],
    ["slightly_easy", "Slightly easy"],
    ["just_right", "Just right"],
    ["slightly_hard", "Slightly hard"],
    ["way_too_hard", "Way too hard"],
  ];
  const rateBtns = ratings
    .map(([v, label]) => `<button class="btn btn-ghost btn-mini daily-rate ${daily.rating === v ? "chosen" : ""}" data-rate="${v}">${label}</button>`)
    .join("");
  const st = _getStreak(daily.pool);
  const poolName = daily.pool === "gen1" ? "Gen I" : "All-gens";
  let streakHtml = "";
  if (_isEvil()) {
    const g = _evilGemText();
    streakHtml = g ? `<div class="daily-streak">${g}</div>` : "";
  } else if (st.current >= 1) {
    // Solved today – show the running win streak.
    streakHtml = `<div class="daily-streak">🔥 ${poolName} win streak: <strong>${st.current}</strong>`
      + `${st.best > st.current ? ` <span class="ds-best">· best ${st.best}</span>` : ""}`
      + `${st.current === 1 ? `<span class="ds-hint"> – solve it again tomorrow to keep it going</span>` : ""}</div>`;
  } else if (daily.outcome !== "win" && st.best > 0) {
    // Just broke a streak.
    streakHtml = `<div class="daily-streak">💔 Win streak reset <span class="ds-best">· best ${st.best}</span>`
      + `<span class="ds-hint"> – solve tomorrow's to start again</span></div>`;
  } else if (daily.outcome !== "win") {
    // Never had a streak yet.
    streakHtml = `<div class="daily-streak ds-muted">Solve a daily to start a 🔥 win streak</div>`;
  }
  el.innerHTML = `
    <div class="daily-result-title">${title}</div>
    <div class="daily-result-line">🔵 ${daily.bluesFound}/9 · ✗ ${daily.mistakes} strikes · 💡 ${daily.hintsUsed} hints · ⏱ ${time}</div>
    ${streakHtml}
    ${answersHtml}
    <div class="daily-rate-label">How was the difficulty?</div>
    <div class="daily-rate-row">${rateBtns}</div>
    ${daily.rating ? _dailyRateFollow(daily.rating) : ""}
    <div class="daily-result-btns">
      <button class="btn btn-share" id="daily-share-btn">${escapeHtml(_shareNudge().button)}</button>
      <button class="btn btn-ghost" id="daily-other-btn">${_isEvil() ? "😈 More evil boards" : `Play the ${daily.pool === "gen1" ? "All-gens" : "Gen I"} puzzle`}</button>
      <button class="btn btn-ghost" id="daily-home-btn">Home</button>
    </div>
    <div class="daily-comments" id="daily-comments"></div>`;
  renderDailyComments();
  // Nudge sharing when they found it hard (see _dailyRateFollow).
  if (daily.rating === "way_too_hard" || daily.rating === "slightly_hard") {
    const sh = $("#daily-share-btn"); if (sh) sh.classList.add("share-pulse");
  }
  $("#daily-share-btn").addEventListener("click", dailyShare);
  $("#daily-other-btn").addEventListener("click", () => _isEvil() ? openEvil() : startDaily(daily.pool === "gen1" ? "mixed" : "gen1"));
  $("#daily-home-btn").addEventListener("click", () => { clearDailyUrl(); showScreen("landing"); });
  $all(".daily-rate", el).forEach((b) => b.addEventListener("click", () => dailyRate(b.dataset.rate)));
}

// ---- Holiday / special-day themes --------------------------------------
// daily_themes (DB) holds a name, emoji, banner line and optional effect for
// special dates, applied to BOTH pools. get_daily_theme(date, pool) also returns
// `ditto` – tile positions drawn as "Ditto versions" (April Fools).
const _theme = { landing: null };
const DITTO_FACE_SVG = `<svg class="ditto-face" viewBox="0 0 40 24" aria-hidden="true">`
  + `<circle cx="12" cy="8" r="2.6" fill="#1b1030"/><circle cx="28" cy="8" r="2.6" fill="#1b1030"/>`
  + `<path d="M11 15 Q20 21 29 15" stroke="#1b1030" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg>`;
function _fetchTheme(date, pool) {
  let req;
  try {
    req = sb.rpc("get_daily_theme", { p_date: date || null, p_pool: pool || null })
      .then(({ data, error }) => (error ? null : (data || null)), () => null);
  } catch (_) { return Promise.resolve(null); }
  const timeout = new Promise((res) => setTimeout(() => res(null), 3000));
  return Promise.race([req, timeout]);
}
function _themeBannerHtml(t) {
  return `<span class="tb-emoji">${escapeHtml(t.emoji || "")}</span><span>${escapeHtml(t.banner || t.name || "")}</span>`;
}
// Fetch this board's theme once per (date, pool); re-render when it arrives.
function _ensureDailyTheme() {
  if (daily.practice || _isBonus() || !daily.date || daily.date === "practice" || !daily.pool) {
    daily.theme = null; daily._themeKey = null; return;
  }
  const key = `${daily.date}:${daily.pool}`;
  if (daily._themeKey === key) return;
  daily._themeKey = key; daily.theme = null;
  _fetchTheme(daily.date, daily.pool).then((t) => {
    if (daily._themeKey !== key || !t) return;
    daily.theme = t;
    if ($("#screen-daily").classList.contains("active")) renderDaily();
    _renderWelcomeTheme();
  });
}
function _renderWelcomeTheme() {
  const el = $("#dwelcome-theme"); if (!el) return;
  el.classList.toggle("hidden", !daily.theme);
  if (daily.theme) el.innerHTML = _themeBannerHtml(daily.theme);
}
function _renderDailyThemeBanner() {
  const el = $("#daily-theme-banner"); if (!el) return;
  el.classList.toggle("hidden", !daily.theme);
  if (daily.theme) el.innerHTML = _themeBannerHtml(daily.theme);
}
// Today's theme on the homepage (banner + effect).
async function loadLandingTheme() {
  _theme.landing = await _fetchTheme(null, null);
  const el = $("#landing-theme-banner");
  if (el) {
    el.classList.toggle("hidden", !_theme.landing);
    if (_theme.landing) el.innerHTML = _themeBannerHtml(_theme.landing);
  }
  _applySeasonalEffect();
}
// Seasonal effect (currently just snow) for whichever screen is showing.
function _applySeasonalEffect() {
  const active = document.querySelector(".screen.active");
  const id = active ? active.id : "";
  const t = id === "screen-landing" ? _theme.landing : id === "screen-daily" ? daily.theme : null;
  _setSnow(!!(t && t.effect === "snow"));
}
function _setSnow(on) {
  let box = document.getElementById("snowfall");
  if (!on) { if (box) box.remove(); return; }
  if (box) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  box = document.createElement("div");
  box.id = "snowfall"; box.setAttribute("aria-hidden", "true");
  let html = "";
  for (let i = 0; i < 40; i++) {
    const size = 4 + Math.random() * 6;
    html += `<i style="left:${(Math.random() * 100).toFixed(1)}%;width:${size.toFixed(1)}px;height:${size.toFixed(1)}px;`
      + `animation-duration:${(7 + Math.random() * 8).toFixed(1)}s;animation-delay:${(-Math.random() * 15).toFixed(1)}s;`
      + `--drift:${(Math.random() * 40 - 20).toFixed(0)}px"></i>`;
  }
  box.innerHTML = html;
  document.body.appendChild(box);
}

// ---- Daily comments (finish screen only) ---------------------------------
// Players who've finished a puzzle can leave one short comment on it and read
// everyone else's. Only shown after finishing, so no spoiler risk. All the real
// checks (finished? swear/slur filter, one per puzzle, no links) run server-side
// in post_daily_comment; a report hides a comment straight away pending review.
const _cmt = { key: null, list: null, loading: false, posting: false };
function _cmtKey() { return `${daily.date}:${daily.pool}`; }
function _cmtAgo(ts) {
  const s = Math.max(0, (Date.now() - new Date(ts).getTime()) / 1000);
  if (s < 60) return "just now";
  if (s < 3600) return `${Math.floor(s / 60)}m ago`;
  if (s < 86400) return `${Math.floor(s / 3600)}h ago`;
  return `${Math.floor(s / 86400)}d ago`;
}
async function _cmtLoad(force) {
  const key = _cmtKey();
  if (!force && _cmt.key === key && _cmt.list) return;
  _cmt.key = key; _cmt.loading = true;
  try {
    const { data, error } = await sb.rpc("get_daily_comments", { p_date: daily.date, p_pool: daily.pool });
    if (error) throw error;
    if (_cmt.key === key) _cmt.list = data || [];
  } catch (err) { console.error(err); if (_cmt.key === key) _cmt.list = []; }
  _cmt.loading = false;
}
async function renderDailyComments() {
  const el = $("#daily-comments");
  if (!el || daily.practice || daily.qa || daily.qaView || !daily.date || !daily.finished) return;
  const key = _cmtKey();
  if (_cmt.key !== key || !_cmt.list) {
    el.innerHTML = `<div class="dc-title">💬 Comments</div><div class="dc-empty">Loading…</div>`;
    await _cmtLoad();
    if (_cmtKey() !== key || !$("#daily-comments")) return; // moved on meanwhile
  }
  const list = _cmt.list || [];
  const mine = list.find((c) => c.is_mine);
  let savedName = "";
  try { savedName = localStorage.getItem("pc_comment_name") || ""; } catch {}
  const form = mine
    ? `<div class="dc-note">Thanks for sharing your thoughts! ✨</div>`
    : `<div class="dc-form">
        <input type="text" id="dc-name" maxlength="20" placeholder="Name (optional – blank = anonymous)" value="${escapeHtml(savedName)}" />
        <textarea id="dc-body" maxlength="280" rows="3" placeholder="How did you find ${_isEvil() ? "this" : "today's"} board? Be kind – only finishers can see these."></textarea>
        <div class="dc-form-row">
          <span class="dc-count" id="dc-count">0/280</span>
          <button class="btn btn-primary btn-mini" id="dc-post">Post comment</button>
        </div>
        <div class="dc-err hidden" id="dc-err"></div>
      </div>`;
  const items = list.length
    ? list.map((c) => `<div class="dc-item${c.is_mine ? " dc-mine" : ""}">
        <div class="dc-meta"><strong>${escapeHtml(c.username || "Anonymous trainer")}</strong>
          <span>· ${_cmtAgo(c.created_at)}</span>
          ${c.is_mine ? `<span class="dc-you">you</span>` : `<button class="dc-report" data-id="${c.id}" title="Report this comment">Report</button>`}
        </div>
        <div class="dc-body">${escapeHtml(c.body)}</div>
      </div>`).join("")
    : `<div class="dc-empty">No comments yet – be the first!</div>`;
  el.innerHTML = `<div class="dc-title">💬 Comments <span class="dc-n">${list.length || ""}</span></div>${form}<div class="dc-list">${items}</div>`;

  const body = $("#dc-body");
  if (body) body.addEventListener("input", () => { $("#dc-count").textContent = `${body.value.length}/280`; });
  const post = $("#dc-post");
  if (post) post.addEventListener("click", dailyPostComment);
  $all(".dc-report", el).forEach((b) => b.addEventListener("click", () => dailyReportComment(b.dataset.id)));
}
async function dailyPostComment() {
  if (_cmt.posting) return;
  const bodyEl = $("#dc-body"), nameEl = $("#dc-name"), errEl = $("#dc-err"), btn = $("#dc-post");
  const text = (bodyEl ? bodyEl.value : "").trim();
  const name = (nameEl ? nameEl.value : "").trim();
  if (text.length < 3) { errEl.textContent = "Your comment is a bit short!"; errEl.classList.remove("hidden"); return; }
  _cmt.posting = true; btn.disabled = true; btn.textContent = "Posting…"; errEl.classList.add("hidden");
  try {
    try { await ensureAuth(); } catch {}
    const { error } = await sb.rpc("post_daily_comment", { p_date: daily.date, p_pool: daily.pool, p_username: name, p_body: text });
    if (error) throw error;
    try { localStorage.setItem("pc_comment_name", name); } catch {}
    await _cmtLoad(true);
    toast("Comment posted!");
    renderDailyComments();
  } catch (err) {
    console.error(err);
    errEl.textContent = (err && err.message) || "Couldn't post – please try again.";
    errEl.classList.remove("hidden");
    btn.disabled = false; btn.textContent = "Post comment";
  } finally { _cmt.posting = false; }
}
async function dailyReportComment(id) {
  if (!confirm("Report this comment? It'll be hidden while we take a look.")) return;
  try {
    await sb.rpc("report_daily_comment", { p_id: id });
    if (_cmt.list) _cmt.list = _cmt.list.filter((c) => c.id !== id);
    toast("Thanks – that comment is hidden while we review it.");
    renderDailyComments();
  } catch (err) { console.error(err); toast("Couldn't report – please try again."); }
}

// A friendly line shown after the player rates the difficulty. Too-easy → come
// back tomorrow when it's tougher (but Sunday is already the week's peak, so
// don't promise "harder tomorrow" then). Too-hard → nudge them to share it with
// a Poképal who might crack it.
function _dailyRateFollow(rating) {
  if (!rating) return "";
  const dd = new Date(`${daily.date}T00:00:00`);
  const isSunday = !isNaN(dd) && dd.getDay() === 0; // Sun = Evil, the week's hardest
  const easy = rating === "way_too_easy" || rating === "slightly_easy";
  const hard = rating === "way_too_hard" || rating === "slightly_hard";
  let msg;
  if (_isEvil()) {
    msg = easy ? "Too easy?! 😳 Then the rest of the Evil Dozen is waiting for you."
      : hard ? "They're meant to hurt! 😈 Know a real Pokémon expert? Send it their way 👇" : "Thanks for the feedback! 🙌";
  } else if (easy && isSunday) {
    msg = "That was Sunday's <strong>Evil</strong> puzzle – the toughest of the week. Nicely done! 💪";
  } else if (easy) {
    msg = "Too easy? 📈 The dailies get tougher as the week goes on – come back tomorrow for a harder one.";
  } else if (hard) {
    msg = "Tough one! 😅 Know any Poképals who'd be up to the challenge? Share it and see if they can crack it 👇";
  } else {
    msg = "Thanks for the feedback! 🙌";
  }
  return `<div class="daily-rate-follow">${msg}</div>`;
}

async function dailyRate(rating) {
  daily.rating = rating;
  renderDailyResult();
  _saveDailyProgress(); // remember the rating so it sticks on revisit
  if (daily.attemptId) {
    try { await sb.rpc("daily_rate_attempt", { p_id: daily.attemptId, p_rating: rating }); }
    catch (err) { console.error(err); }
  }
}

// ---- Daily completion share pop-up ----------------------------------------
// The guess "trail": every tap in the order it happened – a green square for a
// correct blue, a red square for a mistake. It's personal and Wordle-like, but
// leaks NOTHING about where the blue tiles are (change #3), so it's safe to put
// in a shared image. A flawless solve is just a run of greens.
function _dailyTrail() {
  return (daily.taps || [])
    .filter((t) => t.colour !== "assassin") // the assassin ends it; shown separately
    .map((t) => t.colour === "blue");
}
const _MO_FULL = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
function _ordinal(n) {
  const s = ["th", "st", "nd", "rd"], v = n % 100;
  return n + (s[(v - 20) % 10] || s[v] || s[0]);
}
function _dailyDateTitle() {
  const dd = new Date(`${daily.date}T00:00:00`);
  if (isNaN(dd)) return "";
  return `${_MO_FULL[dd.getMonth()]} ${_ordinal(dd.getDate())} ${dd.getFullYear()}`;
}

// The text people actually share. Keeps the "main messages" (outcome, mistakes,
// time, hints, streak) and adds the emoji trail as a spoiler-free visual line.
function _dailyShareText(includeUrl) {
  const time = fmtClock(dailyElapsedSecs());
  const evil = _isEvil();
  const poolLabel = daily.pool === "gen1" ? "Gen I" : "All gens";
  const diff = dailyDifficulty(daily.clues);
  const WD = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  const dd = new Date(`${daily.date}T00:00:00`);
  const dateLabel = isNaN(dd) ? "" : `${WD[dd.getDay()]} ${dd.getDate()} ${_MO_FULL[dd.getMonth()]}`;
  const trail = _dailyTrail().map((w) => (w ? "🟩" : "🟥")).join("");
  const hitAssassin = daily.outcome === "assassin";
  const mistakesText = daily.mistakes === 0
    ? "no mistakes"
    : `❌ ${daily.mistakes} mistake${daily.mistakes === 1 ? "" : "s"}`;
  const outcome = daily.outcome === "win"
    ? `✅ Solved – ${mistakesText}`
    : hitAssassin ? `💀 Hit the assassin – ${daily.bluesFound}/9`
      : `😵 ${daily.bluesFound}/9 – ${mistakesText}`;
  const st = _getStreak(daily.pool);
  const hintsLine = daily.hintsUsed
    ? `💡 ${daily.hintsUsed} hint${daily.hintsUsed === 1 ? "" : "s"}`
    : `🚫 no hints`;
  const lines = [
    evil ? `Pokémon Codenames – ${_evilTitle()} 😈` : daily.theme ? `${daily.theme.emoji} Pokémon Codenames – ${daily.theme.name} Daily 🧩` : `Pokémon Codenames – Daily 🧩`,
    ...(evil ? [] : [`${poolLabel} · ${diff.label}${dateLabel ? ` · ${dateLabel}` : ""}`]),
    ...(trail ? [trail + (hitAssassin ? "💀" : "")] : []),
    outcome,
    `⏱ ${time}`,
    hintsLine,
    ...(st.current >= 1 && !evil ? [`🔥 ${st.current}-day win streak`] : []),
    `Can you beat it? 👇`,
  ];
  if (includeUrl) lines.push(_withRef(dailyUrl(daily.pool)));
  return lines.join("\n");
}

// Paint the trail as DOM squares inside `el` (wraps if long).
function _renderTrailDom(el) {
  const trail = _dailyTrail();
  el.innerHTML = trail
    .map((w) => `<span class="dtrail-sq ${w ? "hit" : "miss"}"></span>`).join("")
    + (daily.outcome === "assassin" ? `<span class="dtrail-sq assassin">💀</span>` : "");
}

function openDailyShareModal() {
  const modal = $("#daily-share-modal");
  if (!modal) return;
  const time = fmtClock(dailyElapsedSecs());
  const diff = dailyDifficulty(daily.clues);
  $("#dshare-title").textContent = `${daily.theme ? daily.theme.emoji + " " : ""}${_isEvil() ? `😈 ${_evilTitle()}` : `${_dailyDateTitle()} (${diff.label})`}`;
  _renderTrailDom($("#dshare-visual"));

  const poolName = daily.pool === "gen1" ? "Gen I" : "All-gens";
  if (daily.outcome === "win") {
    $("#dshare-caption").textContent = daily.mistakes === 0 ? "Perfect solve!" : _isEvil() ? "Evil board solved!" : `${poolName} solved`;
    $("#dshare-headline").textContent = `Solved in ${time}`;
    $("#dshare-sub").textContent =
      `${daily.mistakes === 0 ? "No mistakes" : `${daily.mistakes} mistake${daily.mistakes === 1 ? "" : "s"}`}`
      + ` · ${daily.hintsUsed ? `${daily.hintsUsed} hint${daily.hintsUsed === 1 ? "" : "s"}` : "no hints"}`;
  } else {
    const hit = daily.outcome === "assassin";
    $("#dshare-caption").textContent = hit ? "You hit the assassin!" : "Out of guesses";
    $("#dshare-headline").textContent = `${daily.bluesFound}/9 found`;
    $("#dshare-sub").textContent =
      `${daily.mistakes} mistake${daily.mistakes === 1 ? "" : "s"} · ⏱ ${time}`
      + ` · ${daily.hintsUsed ? `${daily.hintsUsed} hint${daily.hintsUsed === 1 ? "" : "s"}` : "no hints"}`;
  }

  _fillDailyRank();
  _renderShareNudge();
  _renderShareSaveBtn();
  const catchEl = $("#dshare-catch");
  if (catchEl) {
    const nc = daily.newCatches || [];
    const fresh = nc.filter((p) => p.new !== false);
    const shinyNow = nc.filter((p) => p.count === SHINY_AT);
    if (daily.outcome === "win" && nc.length) {
      const parts = [];
      if (fresh.length) parts.push(`📕 ${fresh.length} new: ${fresh.slice(0, 4).map((p) => p.name).join(", ")}${fresh.length > 4 ? "…" : ""}`);
      else parts.push(`📕 ${nc.length} Pokémon caught again`);
      if (shinyNow.length) parts.push(`✨ ${shinyNow.map((p) => p.name).join(", ")} turned shiny!`);
      catchEl.textContent = parts.join(" · ");
      catchEl.hidden = false;
    } else if (daily.outcome === "win" && Array.isArray(daily.newCatches)) {
      catchEl.textContent = "📕 These Pokémon all got away – extra clues pointed to each of them.";
      catchEl.hidden = false;
    } else if (daily.outcome !== "win") {
      catchEl.textContent = _isEvil() ? "📕 These Pokémon got away." : "📕 Today's Pokémon got away – win tomorrow to catch them!";
      catchEl.hidden = false;
    } else catchEl.hidden = true;
  }

  const st = _getStreak(daily.pool);
  const streakEl = $("#dshare-streak");
  if (_isEvil()) {
    streakEl.innerHTML = _evilGemText();
    streakEl.hidden = !streakEl.innerHTML;
  } else if (st.current >= 1) {
    streakEl.innerHTML = `🔥 ${poolName} win streak: <strong>${st.current}</strong>`
      + (st.best > st.current ? ` · best ${st.best}` : "");
    streakEl.hidden = false;
  } else if (daily.outcome !== "win" && st.best > 0) {
    streakEl.innerHTML = `💔 Win streak reset · best ${st.best}`;
    streakEl.hidden = false;
  } else {
    streakEl.hidden = true;
  }
  // "Play the other puzzle" – jump straight to the opposite pool.
  const other = daily.pool === "gen1" ? "mixed" : "gen1";
  const otherBtn = $("#dshare-other");
  if (otherBtn) otherBtn.textContent = _isEvil() ? "😈 More evil boards" : `Play the ${other === "gen1" ? "Gen I" : "All-gens"} puzzle`;
  modal.classList.remove("hidden");
}

// Speed ranking line on the share card (wins only): fastest so far today, or
// top 10% / 25% / half. Hidden for anyone outside the top half, or offline.
async function _fillDailyRank() {
  const el = $("#dshare-rank");
  if (!el) return;
  el.hidden = true;
  if (daily.outcome !== "win" || !daily.attemptId) return;
  try {
    const { data, error } = await sb.rpc("daily_time_rank", { p_id: daily.attemptId });
    if (error || !data || !data.total) return;
    const frac = (data.faster + 1) / data.total;
    let html = "";
    if (data.faster === 0) html = "⚡ You've got the <strong>fastest time</strong> so far today!";
    else if (frac <= 0.10) html = "🏆 Your time is in the <strong>top 10%</strong> today";
    else if (frac <= 0.25) html = "🥈 Your time is in the <strong>top 25%</strong> today";
    else if (frac <= 0.50) html = "👏 Your time is in the <strong>top half</strong> today";
    if (!html) return;
    if (_isEvil()) html = html.replace(" so far today", " so far on this board").replace(" today", " on this board");
    el.innerHTML = html;
    el.hidden = false;
  } catch (_) { /* offline – just leave it out */ }
}

// ============================================================================
// The Evil Dozen – 12 bonus boards, playable any time until the event closes
// (app_config.evil_ends). They run on the daily engine as pool "evil"; `date` is
// a stand-in (2020-01-01..12) whose day is the board number. One go per board,
// gems for each solve (paid once, server-side). They never touch streaks.
// ============================================================================
const EVIL_GEMS = 15, EVIL_GEMS_CLEAN = 25, EVIL_GEMS_ALL = 100;
let _evil = null, _qaEvil = [];
// The number players see. It's the day of the stand-in date, except that boards 1
// and 2 are shown swapped (the easier one first). Only the label moves: results,
// gems and comments stay tied to the date.
const EVIL_NO = { 1: 2, 2: 1 };
function _evilNo(date) { const d = Number(String(date || daily.date || "").slice(-2)); return EVIL_NO[d] || d || "?"; }
function _evilSort(list) { return list.map((b) => ({ ...b, n: _evilNo(b.date) })).sort((a, b) => a.n - b.n); }
function _evilTitle(date) { return `Evil Dozen #${_evilNo(date)}`; }

async function _loadEvil() {
  try {
    const { data, error } = await sb.rpc("list_evil");
    if (error) throw error;
    _evil = data && (data.boards || []).length ? { ...data, boards: _evilSort(data.boards) } : null;
  } catch (err) { console.error(err); }
  return _evil;
}
async function _claimEvil(attemptId) {
  if (!attemptId) return null;
  try {
    const { data, error } = await sb.rpc("claim_evil_gems", { p_id: attemptId });
    if (error) throw error;
    if (data && _gemStatus) _gemStatus.balance = data.balance;
    return data || null;
  } catch (err) { console.error(err); return null; }
}
function _evilGemText() {
  if (daily.outcome !== "win" || !daily.evilGems || !daily.evilGems.gems) return "";
  return `💎 <strong>+${daily.evilGems.gems} gems</strong>${daily.evilGems.bonus ? ` and <strong>+${daily.evilGems.bonus}</strong> for solving all 12! 👑` : ""}`;
}
// A board solved here while offline: send the result now, then claim its gems.
async function _evilSendUnsaved() {
  let sent = false;
  for (const b of (_evil && _evil.boards) || []) {
    const s = b.outcome ? null : _loadDailyProgress(b.date, "evil");
    if (!s || !s.finished || !s.outcome) continue;
    try {
      let id = s.attemptId;
      if (!id) {
        const { data } = await sb.rpc("daily_start_attempt", { p_date: b.date, p_pool: "evil" });
        id = data;
      }
      if (!id) continue;
      const { error } = await sb.rpc("daily_finish_attempt", {
        p_id: id, p_outcome: s.outcome, p_blues: s.bluesFound, p_mistakes: s.mistakes,
        p_hints: s.hintsUsed, p_duration: s.elapsedMs, p_taps: s.taps,
      });
      if (error) continue;
      s.attemptId = id;
      try { localStorage.setItem(_dailyKey(b.date, "evil"), JSON.stringify(s)); } catch {}
      if (s.outcome === "win") await _claimEvil(id);
      sent = true;
    } catch (_) { /* still offline */ }
  }
  if (sent) await _loadEvil();
}

// Homepage card: only there while the event is on.
async function _refreshEvilCta() {
  const el = $("#evil-cta"); if (!el) return;
  await _loadEvil();
  const on = !!(_evil && _evil.open);
  el.classList.toggle("hidden", !on);
  if (!on) return;
  const solved = _evil.boards.filter((b) => b.outcome === "win").length;
  const days = Math.ceil((new Date(_evil.ends) - Date.now()) / 864e5);
  $("#evil-cta-count").textContent = `${solved}/${_evil.boards.length} solved`
    + `${_evil.gems ? ` · ${_evil.gems} 💎 won` : ""} · ${days <= 1 ? "last day!" : `${days} days left`}`;
}

async function openEvil() {
  showScreen("evil");
  window.scrollTo(0, 0);
  try { history.replaceState(null, "", `${window.location.pathname}?evil=1`); } catch {}
  const grid = $("#evil-grid"), sum = $("#evil-summary");
  if (!_evil) grid.innerHTML = `<div class="qa-stats-loading">Loading…</div>`;
  await _loadEvil();
  if (_evil && _evil.open) await _evilSendUnsaved();
  if (!_evil || !_evil.open) {
    grid.innerHTML = "";
    sum.textContent = _evil ? "The Evil Dozen has finished – thanks for playing!" : "Couldn't load the boards – check your connection and try again.";
    return;
  }
  const solved = _evil.boards.filter((b) => b.outcome === "win").length;
  sum.innerHTML = `<strong>${solved}/${_evil.boards.length}</strong> solved · <strong>${_evil.gems}</strong> 💎 won`;
  grid.innerHTML = _evil.boards.map((b) => {
    const local = _loadDailyProgress(b.date, "evil");
    const out = b.outcome || (local && local.finished ? local.outcome : null);
    const cls = out === "win" ? "won" : out ? "lost" : local ? "going" : "";
    const line = out === "win" ? `Solved${b.gems ? ` · +${b.gems} 💎` : ""}` : out ? "Got away" : local ? "Carry on" : "Play";
    const who = b.solvers ? `${b.solvers} solved it` : "Nobody's solved it yet";
    return `<button class="evil-cell ${cls}" data-date="${escapeHtml(b.date)}">
      <span class="evil-n">${out === "win" ? "✓ " : ""}#${b.n}</span><span class="evil-state">${line}</span><span class="evil-who">${who}</span></button>`;
  }).join("");
  $all(".evil-cell", grid).forEach((c) => c.addEventListener("click", async () => {
    const b = _evil.boards.find((x) => x.date === c.dataset.date);
    // Finished on another device: nothing saved here to re-open, and a replay wouldn't count.
    if (b && b.outcome && !_loadDailyProgress(b.date, "evil")) { toast("You've already played this one on another device."); return; }
    startDaily("evil", { date: c.dataset.date });
  }));
}

// QA page: test or view the evil boards, and see how players are doing on them.
async function loadQaEvil() {
  const el = $("#qa-evil"); if (!el) return;
  try {
    const { data, error } = await sb.rpc("evil_stats");
    if (error) throw error;
    _qaEvil = _evilSort(data || []);
  } catch (err) { console.error(err); _qaEvil = []; }
  if (!_qaEvil.length) { el.innerHTML = ""; return; }
  el.innerHTML = `<div class="qa-sec-title">😈 The Evil Dozen</div>
    <div class="qa-sub">Live now for players. Tap to test (blue) or view. Each box shows players who solved it out of those who finished it.</div>
    <div class="qa-evil-grid">${_qaEvil.map((b) => `<div class="qa-cell qa-${b.status}" data-date="${escapeHtml(b.date)}" role="button" tabindex="0">
      <span class="qa-cell-pool">#${b.n}</span><span class="qa-cell-diff">${b.wins}/${b.players}</span></div>`).join("")}</div>`;
  $all(".qa-cell", el).forEach((c) => {
    const go = () => c.classList.contains("qa-blue") ? startQaSequence(c.dataset.date, "evil") : viewQaBoard(c.dataset.date, "evil");
    c.addEventListener("click", go);
    c.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  });
}

// ---- Pokédex ---------------------------------------------------------------
// Catches are stored server-side per (anonymous) user. A win catches the day's
// answers except any an extra clue pointed to (those "get away").
let _pokedexCache = null;
const SHINY_AT = 10; // catch a Pokémon this many times and it turns shiny
let _pokedexView = "gen1";

// Names of the Pokémon the player's revealed extra clues pointed to.
function _dailyHintedNames() {
  const nameAt = {};
  (daily.tiles || []).forEach((t) => (nameAt[t.position] = t.name));
  const keyHints = (daily.key && daily.key.h) || [];
  const hints = (daily.shownHintIdx && daily.shownHintIdx.length)
    ? daily.shownHintIdx.map((i) => keyHints[i]).filter(Boolean)
    : (daily.revealedHints || []);
  const out = new Set();
  hints.forEach((h) => (h.t || []).forEach((pos) => { if (nameAt[pos]) out.add(nameAt[pos]); }));
  return [...out];
}

async function _loadPokedex() {
  if (_pokedexCache) return _pokedexCache;
  try { await ensureAuth(); } catch (_) {}
  const { data, error } = await sb.rpc("get_pokedex");
  if (error) throw error;
  _pokedexCache = data || { mine: [], per_gen: {} };
  return _pokedexCache;
}

async function _refreshPokedexCount() {
  const el = $("#pokedex-cta-count");
  if (!el) return;
  try {
    const d = await _loadPokedex();
    const mine = d.mine || [];
    const g1 = mine.filter((p) => p.id <= 151).length;
    const st = await _loadGemStatus();
    const gems = st && st.balance ? ` · 💎 ${st.balance}` : "";
    el.textContent = mine.length || gems ? `${g1}/151 Gen I · ${mine.length} caught${gems}` : "";
  } catch (_) { el.textContent = ""; }
}

// Gen → [firstId, lastId] (ids are National Dex numbers, in gen order).
function _genRanges(perGen) {
  const out = {}; let start = 1;
  Object.keys(perGen || {}).map(Number).sort((a, b) => a - b).forEach((g) => {
    out[g] = [start, start + perGen[g] - 1]; start += perGen[g];
  });
  return out;
}

async function openPokedex(view) {
  if (view) _pokedexView = view;
  showScreen("pokedex");
  window.scrollTo(0, 0);
  $("#pokedex-grid").innerHTML = "";
  $("#pokedex-summary").innerHTML = `<div class="qa-stats-loading">Loading your Pokédex…</div>`;
  renderGemPanel();
  _renderDeviceNote();
  logDailyEvent("pokedex_open");
  try { renderPokedex(await _loadPokedex()); }
  catch (err) { console.error(err); $("#pokedex-summary").innerHTML = `<div class="qa-stats-loading">Couldn't load your Pokédex – check your connection.</div>`; }
}

function renderPokedex(d) {
  const mine = {}; (d.mine || []).forEach((p) => (mine[p.id] = p));
  const total = Object.keys(mine).length;
  const ranges = _genRanges(d.per_gen);
  const allCount = Object.values(d.per_gen || {}).reduce((a, n) => a + n, 0);
  const count = (lo, hi) => { let n = 0; for (let i = lo; i <= hi; i++) if (mine[i]) n++; return n; };
  const pct = (n, of) => (of ? Math.round((100 * n) / of) : 0);

  const tab = (v, label) => `<button class="btn btn-ghost btn-mini ${_pokedexView === v ? "chosen" : ""}" data-pdx="${v}">${label}</button>`;
  $("#pokedex-tabs").innerHTML = tab("gen1", "Gen I Pokédex") + tab("all", "All generations");
  $all("[data-pdx]", $("#pokedex-tabs")).forEach((b) => b.addEventListener("click", () => { _pokedexView = b.dataset.pdx; renderPokedex(d); }));

  let lo, hi, summary;
  if (_pokedexView === "gen1") {
    [lo, hi] = [1, 151];
    const n = count(1, 151);
    const sh = Object.values(mine).filter((p) => p.id <= 151 && (p.count || 0) >= SHINY_AT).length;
    summary = `<div class="pdx-total">${n} / 151 caught${n === 151 ? " – Gen I complete! 🏆" : ""}${sh ? ` · ✨ ${sh} shiny` : ""}</div>
      <div class="qa-stats-note">Catch the same Pokémon ${SHINY_AT} times and it turns ✨ shiny. Tap or hover a Pokémon to see its count.</div>
      <div class="pdx-bar"><i style="width:${pct(n, 151)}%"></i></div>`;
  } else {
    const g = Number(_pokedexView.replace("gen", "")) || 0;
    const genRows = Object.keys(ranges).map((k) => {
      const [a, b] = ranges[k]; const n = count(a, b);
      return `<div class="pdx-gen ${g === Number(k) ? "chosen" : ""}" data-gen="${k}"><span>Gen ${k}</span>
        <span class="pdx-bar"><i style="width:${pct(n, b - a + 1)}%"></i></span><span>${n}/${b - a + 1}</span></div>`;
    }).join("");
    const badges = [100, 250, 500, 750, allCount].map((m) =>
      `<span class="pdx-badge ${total >= m ? "won" : ""}">${m === allCount ? "🏆 All " + m : "⭐ " + m}</span>`).join("");
    summary = `<div class="pdx-total">${total} / ${allCount} caught across all generations</div>
      <div class="pdx-badges">${badges}</div>${genRows}
      <div class="qa-stats-note">Tap a generation to see its Pokémon.</div>`;
    if (g && ranges[g]) [lo, hi] = ranges[g];
  }
  $("#pokedex-summary").innerHTML = summary;
  $all(".pdx-gen", $("#pokedex-summary")).forEach((r) => r.addEventListener("click", () => { _pokedexView = "gen" + r.dataset.gen; renderPokedex(d); }));
  // When viewing All generations, the generation picked becomes "gen<N>" – keep
  // the All tab highlighted for it.
  if (_pokedexView.startsWith("gen") && _pokedexView !== "gen1") {
    const allBtn = $('[data-pdx="all"]', $("#pokedex-tabs")); if (allBtn) allBtn.classList.add("chosen");
  }

  const grid = $("#pokedex-grid");
  if (!lo) { grid.innerHTML = ""; return; }
  const cells = [];
  for (let i = lo; i <= hi; i++) {
    const p = mine[i];
    const n = p ? (p.count || 0) : 0, shiny = n >= SHINY_AT;
    const mark = p ? (shiny ? "✨" : "") + (p.caught_on && p.rolled_on ? "✓💎" : p.rolled_on ? "💎" : "✓") : "";
    const title = p ? `${p.name}${n ? ` – caught ${n}×${shiny ? " (shiny!)" : ` (${SHINY_AT - n} more for shiny)`}` : ""}${p.rolled_on ? " – rolled " + p.rolled_on : ""}` : `#${i} – not caught yet`;
    cells.push(`<div class="pdx-cell ${p ? "" : "missing"} ${shiny ? "shiny" : ""}" title="${escapeHtml(title)}">
      <span class="pdx-mark">${mark}</span>
      <img src="${SPRITE_BASE}/${shiny ? "shiny/" : ""}${i}.png" alt="${p ? escapeHtml(p.name) : "?"}" loading="lazy" decoding="async">
      <div class="pdx-num">#${i}${n > 1 ? ` · ×${n}` : ""}</div></div>`);
  }
  grid.innerHTML = cells.join("");
}

// ---- Gems, share links & friend badges -------------------------------------
// Earn: +5 per share (3/day), +10 per friend who finishes from your link that
// day (+20 if they're new), max 3 friends/day. Spend (always asked): 25 to save a
// broken streak, 75 to roll a random uncaught Pokémon. All server-side.
const STREAK_SAVE_COST = 25, ROLL_COST = 75;
let _gemStatus = null;
let _myRefCode = null;

async function _loadGemStatus(force) {
  if (_gemStatus && !force) return _gemStatus;
  try {
    const { data } = await sb.rpc("my_gem_status");
    _gemStatus = data || { balance: 0, friends: 0, friend_finishes: 0, shares_today: 0 };
  } catch (_) { _gemStatus = _gemStatus || null; }
  return _gemStatus;
}

async function _loadMyRefCode() {
  try { _myRefCode = localStorage.getItem("pc_refcode"); } catch (_) {}
  if (_myRefCode) return;
  try {
    const { data } = await sb.rpc("my_ref_code");
    if (data) { _myRefCode = data; try { localStorage.setItem("pc_refcode", data); } catch (_) {} }
  } catch (_) {}
}
function _withRef(url) { return _myRefCode ? `${url}${url.includes("?") ? "&" : "?"}r=${encodeURIComponent(_myRefCode)}` : url; }

// Remember a friend's share code for the day we arrived (credited on finish).
function _captureRefParam() {
  const r = new URLSearchParams(window.location.search).get("r");
  if (!r || !/^[a-z0-9]{4,16}$/i.test(r)) return;
  try {
    if (r === localStorage.getItem("pc_refcode")) return; // own link
    localStorage.setItem("pc_ref", JSON.stringify({ code: r, date: _todayStr() }));
  } catch (_) {}
}
async function _creditReferrer() {
  let ref = null;
  try { ref = JSON.parse(localStorage.getItem("pc_ref") || "null"); } catch (_) {}
  if (!ref || !ref.code || !daily.attemptId) return;
  if (ref.date !== daily.date && ref.date !== _todayStr()) { try { localStorage.removeItem("pc_ref"); } catch (_) {} return; }
  try { await sb.rpc("record_referral", { p_code: ref.code, p_attempt: daily.attemptId }); } catch (_) {}
}

async function _claimShareGems() {
  if (!daily.finished || daily.practice || daily.qa || daily.qaView) return;
  try {
    const { data } = await sb.rpc("claim_share_gems");
    if (data && data.awarded) {
      toast(`+${data.awarded} 💎 for sharing! (${data.balance} gems)`);
      if (_gemStatus) _gemStatus.balance = data.balance;
    }
  } catch (_) {}
}

// Is there a broken streak on this pool that gems could save?
function _streakSaveOffer(pool) {
  const s = _getStreak(pool), today = _todayStr();
  if (s.brokenFrom >= 1 && s.brokenOn && _daysApart(s.brokenOn, today) <= 1 && s.saveDeclined !== s.brokenOn)
    return { kind: "lost", n: s.brokenFrom, key: s.brokenOn };
  if (s.lastWon && (s.current || 0) >= 1 && s.lastDate && _daysApart(s.lastDate, today) === 2 && s.saveDeclined !== s.lastDate)
    return { kind: "missed", n: s.current, key: s.lastDate };
  return null;
}
function _applyStreakSave(pool, offer) {
  const s = _getStreak(pool);
  const raw = (() => { try { return JSON.parse(localStorage.getItem(_streakKey(pool))) || {}; } catch (_) { return {}; } })();
  if (offer.kind === "lost") { raw.current = raw.brokenFrom; raw.lastWon = true; delete raw.brokenFrom; delete raw.brokenOn; }
  else { raw.lastDate = _todayStr(-1); raw.lastWon = true; }
  raw.best = Math.max(raw.best || 0, raw.current || 0, s.best || 0);
  try { localStorage.setItem(_streakKey(pool), JSON.stringify(raw)); } catch (_) {}
}
function _declineStreakSave(pool, offer) {
  try {
    const raw = JSON.parse(localStorage.getItem(_streakKey(pool))) || {};
    raw.saveDeclined = offer.key;
    localStorage.setItem(_streakKey(pool), JSON.stringify(raw));
  } catch (_) {}
}

// Ask (never automatic) whether to spend gems to save the streak.
async function _promptStreakSave(pool, offer) {
  const st = await _loadGemStatus(true);
  const bal = st ? st.balance : 0;
  if (bal < STREAK_SAVE_COST) return false;
  const poolName = pool === "gen1" ? "Gen I" : "All-gens";
  const why = offer.kind === "lost" ? "Today's puzzle got away" : "You missed yesterday's puzzle";
  const yes = await _gemConfirm(`🛡️ Save your ${offer.n}-day streak?`,
    `${why}, which breaks your ${poolName} win streak. Spend ${STREAK_SAVE_COST} 💎 to keep it going? (You have ${bal}.)`,
    `Save it – ${STREAK_SAVE_COST} 💎`, "Let it go");
  if (!yes) { _declineStreakSave(pool, offer); return false; }
  try {
    const { data } = await sb.rpc("spend_gems", { p_amount: STREAK_SAVE_COST, p_reason: "streak_save", p_ref: `${pool}:${offer.key}` });
    if (!data || !data.ok) { toast("Not enough gems."); return false; }
    _applyStreakSave(pool, offer);
    if (_gemStatus) _gemStatus.balance = data.balance;
    toast(`🛡️ Streak saved! ${data.balance} 💎 left`);
    return true;
  } catch (_) { toast("Couldn't save your streak – check your connection."); return false; }
}
async function _maybeOfferStreakSave(pool) {
  if (daily.practice || daily.qa) return;
  const offer = _streakSaveOffer(pool);
  if (offer && offer.kind === "missed") await _promptStreakSave(pool, offer);
}
async function _renderShareSaveBtn() {
  const el = $("#dshare-save");
  if (!el) return;
  el.hidden = true;
  if (daily.outcome === "win" || daily.practice || daily.qa || _isEvil()) return;
  const offer = _streakSaveOffer(daily.pool);
  if (!offer || offer.kind !== "lost") return;
  const st = await _loadGemStatus(true);
  const bal = st ? st.balance : 0;
  el.innerHTML = bal >= STREAK_SAVE_COST
    ? `<button class="btn btn-ghost" id="dshare-save-btn">🛡️ Save your ${offer.n}-day streak – ${STREAK_SAVE_COST} 💎</button>`
    : `<div class="dshare-save-note">🛡️ ${STREAK_SAVE_COST} 💎 would save your ${offer.n}-day streak – you have ${bal}. Earn gems when friends finish a puzzle from your share link.</div>`;
  el.hidden = false;
  const b = $("#dshare-save-btn");
  if (b) b.addEventListener("click", async () => {
    if (await _promptStreakSave(daily.pool, offer)) { el.hidden = true; openDailyShareModal(); }
  });
}

// Small promise-based yes/no dialog in the site's style.
function _gemConfirm(title, body, yesLabel, noLabel) {
  return new Promise((resolve) => {
    const wrap = document.createElement("div");
    wrap.className = "dshare-overlay gem-confirm";
    wrap.innerHTML = `<div class="dshare-card"><div class="dshare-title">${escapeHtml(title)}</div>
      <div class="dshare-sub" style="margin:10px 0 16px">${escapeHtml(body)}</div>
      <div class="dshare-btns"><button class="btn btn-primary" data-a="y">${escapeHtml(yesLabel)}</button>
      <button class="btn btn-ghost" data-a="n">${escapeHtml(noLabel)}</button></div></div>`;
    const done = (v) => { wrap.remove(); resolve(v); };
    wrap.querySelector('[data-a="y"]').addEventListener("click", () => done(true));
    wrap.querySelector('[data-a="n"]').addEventListener("click", () => done(false));
    document.body.appendChild(wrap);
  });
}

// Friend badges: Poké → Great → Ultra → Master Ball at 1 / 5 / 10 / 25.
// Different friends: 1/5/10/25. Total friend finishes: 5/25/50/100.
const _BALL_NAMES = ["Poké Ball", "Great Ball", "Ultra Ball", "Master Ball"];
const _BALLS_FRIENDS = [1, 5, 10, 25], _BALLS_FINISHES = [5, 25, 50, 100];
function _ballBadges(n, what, tiers) {
  return tiers.map((m, i) => [m, _BALL_NAMES[i]]).map(([m, name]) =>
    `<span class="pdx-badge ${n >= m ? "won" : ""}" title="${m} ${what}">◓ ${name} <em>${m}</em></span>`).join("");
}
async function renderGemPanel() {
  const el = $("#pokedex-gems");
  if (!el) return;
  const st = await _loadGemStatus(true);
  if (!st) { el.innerHTML = ""; return; }
  const can = st.balance >= ROLL_COST;
  el.innerHTML = `
    <div class="gem-bal">💎 <strong>${st.balance}</strong> gems</div>
    <div class="qa-stats-note">Earn gems by sharing your result: when a friend opens your link and finishes that day's puzzle, you get <strong>+10 💎</strong> (or <strong>+20 💎</strong> if they're new to the site) – up to 3 friends a day.${_evil && _evil.open ? " You can also win gems on the 😈 Evil Dozen until the end of the year." : ""} Spend them on 🛡️ streak saves (25) or 🎲 random Pokémon (75).</div>
    <div class="gem-actions">
      <button class="btn btn-ghost btn-mini" data-roll="gen1" ${can ? "" : "disabled"}>🎲 Roll a Gen I Pokémon – ${ROLL_COST} 💎</button>
      <button class="btn btn-ghost btn-mini" data-roll="all" ${can ? "" : "disabled"}>🎲 Roll any Pokémon – ${ROLL_COST} 💎</button>
    </div>
    <details class="gem-badges"><summary>🏅 Friend badges – ${st.friends} friend${st.friends === 1 ? "" : "s"}, ${st.friend_finishes} puzzle${st.friend_finishes === 1 ? "" : "s"}</summary>
    <div class="gem-sub">👥 Different friends who've played from your links: <strong>${st.friends}</strong></div>
    <div class="pdx-badges">${_ballBadges(st.friends, "different friends", _BALLS_FRIENDS)}</div>
    <div class="gem-sub">🧩 Total puzzles friends have finished from your links: <strong>${st.friend_finishes}</strong>
      <span class="qa-stats-note">(one friend playing on 3 different days counts 3 here, but 1 above)</span></div>
    <div class="pdx-badges">${_ballBadges(st.friend_finishes, "friend finishes", _BALLS_FINISHES)}</div>
    </details>`;
  $all("[data-roll]", el).forEach((b) => b.addEventListener("click", async () => {
    const scope = b.dataset.roll;
    const ok = await _gemConfirm("🎲 Roll a random Pokémon?",
      `Spend ${ROLL_COST} 💎 for a random ${scope === "gen1" ? "Gen I " : ""}Pokémon you haven't caught yet. It'll be marked 💎 in your Pokédex.`,
      `Roll – ${ROLL_COST} 💎`, "Not now");
    if (!ok) return;
    try {
      const { data } = await sb.rpc("pokedex_roll", { p_scope: scope });
      if (data && data.ok) { toast(`🎲 You got ${data.name}!`); _pokedexCache = null; openPokedex(scope === "gen1" ? "gen1" : "all"); }
      else if (data && data.complete) toast("You've already got them all!");
      else toast("Not enough gems.");
    } catch (_) { toast("Couldn't roll – check your connection."); }
  }));
}

// ---- Saving progress (accounts) ------------------------------------------
// Every browser already has an anonymous Supabase user; "saving" keeps that same
// user id. Email: attach an address (6-digit code). Save code: a phrase whose
// hash is stored. Signing in / restoring on another device COMBINES that
// device's progress with the saved one (server-side _merge_user).
let _account = null;

async function _loadAccount(force) {
  if (_account && !force) return _account;
  try { const { data } = await sb.rpc("my_account"); _account = data || null; } catch (_) {}
  return _account;
}
function _isSaved(a) { return !!(a && (a.email || a.has_code)); }

async function _renderDeviceNote() {
  const el = $("#pdx-device-note");
  if (!el) return;
  const a = await _loadAccount();
  el.innerHTML = _isSaved(a)
    ? `💾 Your Pokédex is saved${a.email ? ` to ${escapeHtml(a.email)}` : " with your save code"} – it's safe on any device.`
    : `📱 Your Pokédex is kept on this device. <a id="pdx-save-link">Save your progress</a> so you don't lose it if you clear your browser or switch phone.`;
  const l = $("#pdx-save-link"); if (l) l.addEventListener("click", openAccount);
}

// Show the save prompt once there's something worth losing.
async function _maybeShowSavePrompt() {
  const box = $("#save-prompt"), dot = $("#hdr-account-dot");
  if (!box) return;
  const a = await _loadAccount(true);
  _refreshStarterCta(); // a signed-in regular on a new device isn't new
  const worth = a && !_isSaved(a) && (a.wins >= 3 || a.dex >= 30 || a.gems >= 25 ||
    Math.max(_getStreak("gen1").current || 0, _getStreak("mixed").current || 0) >= 3);
  if (dot) dot.classList.toggle("hidden", !worth);
  const snoozed = a && a.save_prompt_off && a.save_prompt_off > _todayStr();
  box.classList.toggle("hidden", !worth || !!snoozed);
  if (worth) $("#save-prompt-text").textContent =
    `You've caught ${a.dex} Pokémon${a.gems ? ` and have ${a.gems} 💎` : ""} on this device. Save your progress so you never lose it – and play on any device.`;
}

async function openAccount() {
  showScreen("account");
  window.scrollTo(0, 0);
  await renderAccount(true);
}
async function renderAccount(force) {
  const a = await _loadAccount(force) || {};
  const saved = _isSaved(a);
  $("#acct-status").textContent = a.email ? `Saved to ${a.email} ✅`
    : a.has_code ? "Saved with a save code ✅" : "Not saved yet – your progress is only on this device.";
  $("#acct-email-card").classList.toggle("hidden", !!a.email);
  $("#acct-signout").classList.toggle("hidden", !a.email);
  $("#acct-name").value = a.display_name || "";
  $("#acct-remind").checked = !!a.remind_streak;
  $("#acct-code-make").textContent = a.has_code ? "Make a new save code" : "Make my save code";
  void saved;
}
function _acctMsg(id, text, ok) {
  const el = $(id); el.textContent = text || ""; el.className = "acct-msg" + (text ? (ok ? " ok" : " err") : "");
}
async function _afterAccountChange() {
  _account = null; _pokedexCache = null; _gemStatus = null;
  try { localStorage.removeItem("pc_refcode"); localStorage.removeItem("pc_streak_sync:gen1"); localStorage.removeItem("pc_streak_sync:mixed"); } catch (_) {}
  _myRefCode = null; _loadMyRefCode();
  await syncRealtimeAuth();
  _seedStreaksFromServer();
  await renderAccount(true);
  _maybeShowSavePrompt();
}

// Short words for save codes (Gen I names everyone can spell-ish).
const _SAVE_WORDS = ("pikachu bulbasaur ivysaur venusaur charmander charmeleon charizard squirtle wartortle blastoise caterpie metapod butterfree weedle kakuna beedrill pidgey pidgeotto pidgeot rattata raticate spearow fearow ekans arbok raichu sandshrew sandslash clefairy clefable vulpix ninetales jigglypuff wigglytuff zubat golbat oddish gloom vileplume paras parasect venonat venomoth diglett dugtrio meowth persian psyduck golduck mankey primeape growlithe arcanine poliwag poliwhirl poliwrath abra kadabra alakazam machop machoke machamp bellsprout weepinbell victreebel tentacool tentacruel geodude graveler golem ponyta rapidash slowpoke slowbro magnemite magneton doduo dodrio seel dewgong grimer muk shellder cloyster gastly haunter gengar onix drowzee hypno krabby kingler voltorb electrode exeggcute exeggutor cubone marowak hitmonlee hitmonchan lickitung koffing weezing rhyhorn rhydon chansey tangela kangaskhan horsea seadra goldeen seaking staryu starmie scyther jynx electabuzz magmar pinsir tauros magikarp gyarados lapras ditto eevee vaporeon jolteon flareon porygon omanyte omastar kabuto kabutops aerodactyl snorlax articuno zapdos moltres dratini dragonair dragonite mewtwo mew").split(" ");
function _makeSaveCode() {
  const r = new Uint32Array(5); crypto.getRandomValues(r);
  const w = [0, 1, 2, 3].map((i) => _SAVE_WORDS[r[i] % _SAVE_WORDS.length]);
  return `${w.join("-")}-${100 + (r[4] % 900)}`;
}

function initAccountScreen() {
  $("#acct-back-btn").addEventListener("click", () => showScreen("landing"));
  $("#save-prompt-go").addEventListener("click", openAccount);
  $("#save-prompt-later").addEventListener("click", async () => {
    $("#save-prompt").classList.add("hidden");
    try { await sb.rpc("snooze_save_prompt"); _account = null; } catch (_) {}
  });

  // Save with email: attach it to this anonymous user (keeps the same id).
  let pendingEmail = null;
  $("#acct-email-send").addEventListener("click", async () => {
    const email = $("#acct-email").value.trim();
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return _acctMsg("#acct-email-msg", "Please enter a valid email.");
    _acctMsg("#acct-email-msg", "Sending…", true);
    const { error } = await sb.auth.updateUser({ email });
    if (error) {
      const taken = /already|registered|exists/i.test(error.message || "");
      return _acctMsg("#acct-email-msg", taken
        ? "That email already has saved progress – use “Already saved on another device?” below to bring it here."
        : `Couldn't send the code: ${error.message}`);
    }
    pendingEmail = email;
    $("#acct-code-row").classList.remove("hidden");
    _acctMsg("#acct-email-msg", `Code sent to ${email} – check your inbox (and spam).`, true);
  });
  $("#acct-otp-go").addEventListener("click", async () => {
    const token = $("#acct-otp").value.replace(/\s/g, "");
    if (!pendingEmail || !token) return;
    const { error } = await sb.auth.verifyOtp({ email: pendingEmail, token, type: "email_change" });
    if (error) return _acctMsg("#acct-email-msg", "That code didn't work – check it and try again.");
    try { await sb.rpc("update_profile", { p_name: $("#acct-name").value, p_remind: $("#acct-remind").checked }); } catch (_) {}
    _acctMsg("#acct-email-msg", "Saved! 🎉 Your progress is now safe.", true);
    $("#acct-code-row").classList.add("hidden");
    await _afterAccountChange();
  });

  // Save code (no personal data).
  $("#acct-code-make").addEventListener("click", async () => {
    const code = _makeSaveCode();
    const { data, error } = await sb.rpc("set_save_code", { p_code: code });
    const box = $("#acct-codebox");
    box.classList.remove("hidden");
    if (error || !data) { box.textContent = "Couldn't make a code – check your connection."; return; }
    let copied = false;
    try { await navigator.clipboard.writeText(code); copied = true; } catch (_) {}
    box.innerHTML = `${escapeHtml(code)}
      <div class="acct-row"><button class="btn btn-ghost btn-mini" id="acct-code-copy">📋 Copy code</button></div>
      <small>${copied ? "✅ Copied to your clipboard. " : ""}Keep it somewhere safe (a note or screenshot) – it won't be shown again. Any older code stops working.</small>`;
    $("#acct-code-copy").addEventListener("click", async () => {
      try { await navigator.clipboard.writeText(code); toast("Save code copied"); }
      catch (_) { toast("Couldn't copy – please write it down."); }
    });
    await _afterAccountChange();
  });

  // Sign in on this device (combines this device's progress into the account).
  let signinEmail = null, ticket = null;
  $("#acct-signin-send").addEventListener("click", async () => {
    const email = $("#acct-signin-email").value.trim();
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return _acctMsg("#acct-signin-msg", "Please enter a valid email.");
    _acctMsg("#acct-signin-msg", "Sending…", true);
    try { const { data } = await sb.rpc("create_merge_ticket"); ticket = data || null; } catch (_) { ticket = null; }
    const { error } = await sb.auth.signInWithOtp({ email, options: { shouldCreateUser: false } });
    if (error) return _acctMsg("#acct-signin-msg", /not found|signups not allowed|invalid/i.test(error.message || "")
      ? "We couldn't find saved progress for that email." : `Couldn't send the code: ${error.message}`);
    signinEmail = email;
    $("#acct-signin-code-row").classList.remove("hidden");
    _acctMsg("#acct-signin-msg", `Code sent to ${email}.`, true);
  });
  $("#acct-signin-go").addEventListener("click", async () => {
    const token = $("#acct-signin-otp").value.replace(/\s/g, "");
    if (!signinEmail || !token) return;
    const { error } = await sb.auth.verifyOtp({ email: signinEmail, token, type: "email" });
    if (error) return _acctMsg("#acct-signin-msg", "That code didn't work – check it and try again.");
    const { data } = await sb.auth.getSession(); state.user = data.session && data.session.user;
    if (ticket) { try { await sb.rpc("claim_merge_ticket", { p_token: ticket }); } catch (_) {} }
    _acctMsg("#acct-signin-msg", "Signed in – this device's progress has been combined with your account. 🎉", true);
    $("#acct-signin-code-row").classList.add("hidden");
    await _afterAccountChange();
  });

  // Restore with a save code (moves that progress onto this device).
  $("#acct-restore-go").addEventListener("click", async () => {
    const code = $("#acct-restore-code").value.trim();
    if (code.length < 10) return _acctMsg("#acct-signin-msg", "Please enter your whole save code.");
    const { data, error } = await sb.rpc("restore_save_code", { p_code: code });
    if (error || !data) return _acctMsg("#acct-signin-msg", "Couldn't check that code – try again.");
    if (!data.ok) return _acctMsg("#acct-signin-msg", data.error || "That code didn't work.");
    _acctMsg("#acct-signin-msg", "Progress restored and combined with this device. 🎉", true);
    $("#acct-restore-code").value = "";
    await _afterAccountChange();
  });

  $("#acct-name-save").addEventListener("click", async () => {
    const { data, error } = await sb.rpc("update_profile", { p_name: $("#acct-name").value, p_remind: $("#acct-remind").checked });
    if (error || !data) return _acctMsg("#acct-name-msg", "Couldn't save – try again.");
    _acctMsg("#acct-name-msg", data.ok ? "Saved." : data.error, data.ok);
  });
  $("#acct-remind").addEventListener("change", async () => {
    try { await sb.rpc("update_profile", { p_name: $("#acct-name").value, p_remind: $("#acct-remind").checked }); } catch (_) {}
  });

  $("#acct-signout").addEventListener("click", async () => {
    if (!confirm("Sign out of this device? Your progress stays saved to your email – sign back in any time.")) return;
    await sb.auth.signOut();
    await ensureAuth();
    await _afterAccountChange();
  });
  $("#acct-delete").addEventListener("click", async () => {
    if (!confirm("Delete all your data – solves, streaks, Pokédex, gems and any saved email? This can't be undone.")) return;
    const { data } = await sb.rpc("delete_my_account");
    if (!data) return toast("Couldn't delete – try again.");
    try { Object.keys(localStorage).filter((k) => k.startsWith("pc_")).forEach((k) => localStorage.removeItem(k)); } catch (_) {}
    await sb.auth.signOut();
    await ensureAuth();
    toast("All your data has been deleted.");
    await _afterAccountChange();
    showScreen("landing");
  });
}

function closeDailyShareModal() {
  const modal = $("#daily-share-modal");
  if (modal) modal.classList.add("hidden");
}

// Best-effort analytics ping (share / copy / tutorial). Non-blocking; failures
// (e.g. offline) are swallowed. Server whitelists the event vocabulary.
function logDailyEvent(event) {
  try {
    const pool = ["gen1", "mixed", "evil", "starter"].includes(daily.pool) ? daily.pool : null;
    const date = (daily.date && daily.date !== "practice") ? daily.date : null;
    sb.rpc("log_daily_event", { p_event: event, p_pool: pool, p_date: date }).then(() => {}, () => {});
  } catch (_) { /* ignore */ }
}

// ---- Share-message test ---------------------------------------------------
// Each finished daily gets one of these messages at random (kept the same for
// that puzzle on this device). We log "seen" and "share" per message so the QA
// page can show which one gets the most shares.
// Round 1 (Dec 2026: gems / challenge / streak / pokedex) got 2 shares from 386
// views, so rewards and bragging don't work. Round 2 (Jan 2027) asks players to
// picture ONE real person, and sends an invitation rather than a score.
const SHARE_NUDGES = {
  control:  { button: "↗ Share result", when: () => true, line: () => "" },
  whatsapp: { button: "💬 Send on WhatsApp", when: () => true, wa: true,
              line: () => "💬 Is there a friend on WhatsApp who loves Pokémon? Send them today's puzzle.",
              invite: () => "I just played this daily Pokémon puzzle and thought of you 😊 You get a few one-word clues and have to find 9 hidden Pokémon. Have a go!" },
  kids:     { button: "🎒 Send to a young fan", when: () => _nudgeDow() >= 1 && _nudgeDow() <= 3,
              line: () => "🎒 Is there a kid in your life who loves Pokémon? Today's puzzle is one of the easier ones of the week, so it's a good one for them to try.",
              invite: () => "This daily Pokémon puzzle might be fun for the young Pokémon fan in your life! Mondays to Wednesdays are the easier ones, so today's a good day to try it." },
  expert:   { button: "🧠 Test an expert", when: () => daily.outcome === "win" && (_nudgeDow() === 0 || _nudgeDow() >= 4),
              line: () => "🧠 Who's the biggest Pokémon expert you know? Today's is one of the tougher puzzles of the week – see if they can crack it.",
              invite: () => `You're the biggest Pokémon expert I know, so see if you can crack today's puzzle! I got it in ${fmtClock(dailyElapsedSecs())} 😏` },
  stuck:    { button: "🆘 Ask a friend", when: () => daily.outcome !== "win",
              line: () => "🆘 This one got away! Who do you know who'd have cracked it?",
              invite: () => `Today's Pokémon puzzle beat me – I only found ${daily.bluesFound} of the 9. Can you do any better?` },
};
function _nudgeDow() { return new Date(`${daily.date}T00:00:00`).getDay(); } // 0 = Sunday
function _nudgeKey() { return `pc_nudge2:${daily.date}:${daily.pool}`; }
function _shareNudge() {
  if (_isEvil()) return { id: null, button: "↗ Share result", line: () => "" }; // not part of the test
  const ids = Object.keys(SHARE_NUDGES).filter((k) => SHARE_NUDGES[k].when());
  let id = null;
  try { id = localStorage.getItem(_nudgeKey()); } catch (_) {}
  if (!ids.includes(id)) {
    id = ids[Math.floor(Math.random() * ids.length)];
    try { localStorage.setItem(_nudgeKey(), id); } catch (_) {}
  }
  return { id, ...SHARE_NUDGES[id] };
}
function _nudgeLog(kind) { // kind: "seen" | "share" – once per puzzle per device
  if (daily.practice || daily.qa || daily.qaView || !daily.date || !daily.finished) return;
  if (_isEvil()) return;
  const n = _shareNudge(), flag = `${_nudgeKey()}:${kind}`;
  try { if (localStorage.getItem(flag)) return; localStorage.setItem(flag, "1"); } catch (_) {}
  logDailyEvent(`nudge_${kind}_${n.id}`);
}
function _renderShareNudge() {
  const el = $("#dshare-nudge"), btn = $("#dshare-text");
  if (!el) return;
  const n = _shareNudge(), text = n.line();
  el.textContent = text; el.hidden = !text;
  if (btn) btn.textContent = n.button.replace("↗ ", "");
  _nudgeLog("seen");
}

function dailyShareText() {
  _nudgeLog("share");
  logDailyEvent("share");
  const n = _shareNudge();
  if (n.invite) {
    const text = `${n.invite()}\n${_withRef(dailyUrl(daily.pool))}`;
    if (n.wa) { window.open(`https://wa.me/?text=${encodeURIComponent(text)}`, "_blank", "noopener"); return; }
    nativeShare({ title: "Pokémon Codenames", text });
    return;
  }
  nativeShare({ title: `Pokémon Codenames – ${_isEvil() ? _evilTitle() : "Daily"}`, text: _dailyShareText(true) });
}

async function dailyCopyText() {
  _nudgeLog("share");
  logDailyEvent("copy");
  const text = _dailyShareText(true);
  try {
    await navigator.clipboard.writeText(text);
    toast("Copied to clipboard");
  } catch (_) {
    // Fallback for browsers without the async clipboard API.
    const ta = document.createElement("textarea");
    ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); toast("Copied to clipboard"); }
    catch { toast("Couldn't copy – long-press to select"); }
    ta.remove();
  }
}

// Kept as the entry point used by the inline result button.
function dailyShare() { dailyShareText(); }

// ============================================================================
// Boot
// ============================================================================
function goHome() {
  // Strip any ?code= so a refresh doesn't deep-join, hide the win overlay,
  // drop the room pill, and show the landing page. Session is left intact.
  try { history.replaceState(null, "", window.location.pathname); } catch {}
  const overlay = $("#win-overlay");
  if (overlay) overlay.classList.add("hidden");
  dailyPauseTimer(); // if leaving a daily mid-solve, bank the time
  setRoomPill(null);
  showScreen("landing");
}

async function boot() {
  initLandingScreen();
  initLobbyScreen();
  initGameScreen();
  initSoundToggle();
  initDaily();
  loadLandingTheme(); // today's holiday banner / effect on the homepage (best-effort)

  // Tapping the brand (logo + name) always returns to the homepage, from any
  // screen. Keeps the stored session so the game can be rejoined via its link.
  const brand = $("#brand-home");
  if (brand) {
    brand.addEventListener("click", goHome);
    brand.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); goHome(); }
    });
  }

  $("#refresh-btn").addEventListener("click", async () => {
    await resyncRoom();
    toast("Refreshed.");
  });

  await ensureAuth();
  await syncRealtimeAuth();
  await syncServerClock();
  sb.auth.onAuthStateChange(() => syncRealtimeAuth());
  _seedStreaksFromServer(); // one-time backfill of earned win streaks from the server
  _captureRefParam();       // arrived via a friend's share link? remember it for today
  _loadMyRefCode();         // this player's own code, added to their share links

  // Self-healing: on focus/visibility, on a steady background interval, and a
  // once-a-second tick just to keep the timer display moving.
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible") { resyncRoom(); dailyResumeTimer(); }
    else dailyPauseTimer(); // tab hidden / app backgrounded -> pause the daily timer
  });
  window.addEventListener("focus", () => { resyncRoom(); dailyResumeTimer(); });
  window.addEventListener("blur", () => dailyPauseTimer()); // clicked away -> pause
  setInterval(pollTick, POLL_MS);
  setInterval(() => {
    if (state.room && $("#screen-game").classList.contains("active")) renderTimer();
    if ($("#screen-daily").classList.contains("active") && daily.timerOn && !daily.finished) {
      const el = $("#daily-timer");
      if (el) el.textContent = fmtClock(dailyElapsedSecs());
    }
  }, 1000);

  _migrateOldSession(); // one-time migration from old single-session key

  // QA / playtest deep-link (unlisted): ?qa=<token> opens the QA overview grid of
  // upcoming boards; tapping a blue (untested) board starts a testing run.
  let qaParam = new URLSearchParams(window.location.search).get("qa");
  // Home-screen (PWA) launches use the manifest's start_url ("/") and drop the
  // ?qa token — so the icon would open the homepage. Restore the token from
  // localStorage when the app is launched standalone (i.e. from the icon the
  // owner saved from a ?qa URL). Normal Safari tabs never auto-enter QA.
  if (!qaParam) {
    try {
      const stored = localStorage.getItem("pc_qa");
      const standalone = window.navigator.standalone === true
        || (window.matchMedia && window.matchMedia("(display-mode: standalone)").matches);
      if (stored && standalone) qaParam = stored;
    } catch {}
  }
  if (qaParam) {
    qaSecret = qaParam; // remember the token so feedback submits are trusted
    try { localStorage.setItem("pc_qa", qaParam); } catch {}
    // iOS: drop the web-app manifest so "Add to Home Screen" from this ?qa URL
    // captures THIS url as the launch URL (not the manifest's start_url "/"),
    // so the saved icon opens the QA page directly.
    try { const mf = document.querySelector('link[rel="manifest"]'); if (mf) mf.remove(); } catch {}
    await showQaOverview();
    return;
  }

  // Daily deep-link: ?daily=1 (Gen I) / ?daily=all (mixed) opens that puzzle.
  const dailyDeep = poolFromParam(new URLSearchParams(window.location.search).get("daily"));
  if (dailyDeep) {
    await startDaily(dailyDeep);
    return;
  }

  if (new URLSearchParams(window.location.search).has("evil")) { await openEvil(); return; }

  const inviteCode = new URLSearchParams(window.location.search).get("code");
  if (inviteCode) {
    // If we already have a session for this room code, jump straight in
    const saved = _findSessionForCode(inviteCode);
    if (saved) {
      state.roomId = saved.roomId;
      state.playerId = saved.playerId;
      state.nickname = saved.nickname || "";
      try {
        await enterRoom();
        return;
      } catch (err) {
        console.error(err);
        _removeSession(saved.roomId);
        // fall through to quick-join overlay
      }
    }
    // No saved session for this code – show quick-join overlay
    const el = $("#quick-join-code");
    el.textContent = inviteCode.toUpperCase();
    el.dataset.code = inviteCode.toUpperCase();
    $("#quick-join-overlay").classList.remove("hidden");
    return;
  }

  // No invite code – restore the most recently visited game ONLY if it's still
  // in progress. Landing on the bare site URL should open the homepage, not
  // reopen the end-of-game banner of a game that's already finished. We peek at
  // the room status first so a finished game never even flashes on screen.
  const last = _findLastSession();
  if (last) {
    state.roomId = last.roomId;
    state.playerId = last.playerId;
    state.nickname = last.nickname || "";
    try {
      await fetchRoom();
      if (state.room && state.room.status !== "finished") {
        await enterRoom();
        return;
      }
      // Finished (or unreadable): fall through to the homepage. Keep the stored
      // session so a ?code deep-link can still reopen it later.
      state.room = null;
      state.roomId = null;
      state.playerId = null;
    } catch (err) {
      console.error(err);
      _removeSession(last.roomId);
    }
  }

  showScreen("landing");
}

boot();
