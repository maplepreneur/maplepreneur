// Pure selectors. No polling; bindings follow the original widgets' status models.
function sound(available, muted, volume, phones) {
  if (!available) return "volume0"
  if (muted) return phones ? "headphones-muted" : "volume0"
  if (!(volume > 0)) return phones ? "headphones" : "silent"
  const band = volume > 1.001 ? 4 : volume >= 0.67 ? 3 : volume >= 0.34 ? 2 : 1
  return phones ? "phones"+band : band === 4 ? "volume-boost" : "volume"+band
}
function link(kind, strength, wifi) {
  if (kind === "ethernet") return "ethernet"
  if (kind !== "wifi") return wifi ? "wifi0" : "network-off"
  return !isFinite(strength) || strength <= 20 ? "wifi-weak" : "wifi"+Math.min(4,Math.ceil(strength / 20)-1)
}
function power(fraction, charging, hold, full) {
  var n = Math.min(10,Math.max(0,Math.round((fraction || 0)*10)))
  return (hold ? "hold" : charging ? "charge" : "battery") + (full ? 10 : n)
}
function radio(enabled, connected, scanning) {
  return !enabled ? "bluetooth-off" : connected ? "bluetooth-connected" : scanning ? "bluetooth-search" : "bluetooth"
}
function microphone(muted, auto, gain) {
  return muted ? "mic-muted" : auto ? "mic" : gain < 18 ? "mic-low" : gain >= 28 ? "mic-high" : "mic"
}
function sky(now, glyph) {
  var c = now ? Number(now.openMeteoWeatherCode) : NaN
  var night = now && Number(now.isDay) === 0
  if (isFinite(c) && now.openMeteoWeatherCode !== null) {
    if (c === 0) return night ? "night" : "clear"
    if (c <= 2) return night ? "partly-night" : "partly"
    if (c === 3) return "cloudy"
    if (c === 45 || c === 48) return "fog"
    if ([56,57,66,67].indexOf(c) !== -1) return "sleet"
    if (c >= 51 && c <= 55) return "drizzle"
    if ((c >= 61 && c <= 65) || (c >= 80 && c <= 82)) return "rain"
    if ((c >= 71 && c <= 77) || c === 85 || c === 86) return "snow"
    if (c >= 95) return "storm"
  }
  if (now && [266,293,296].indexOf(Number(now.weatherCode)) !== -1) return "drizzle"
  const l = {"":"night","":"clear","":"partly-night","":"partly","":"cloudy","\ue346":"fog","\ue313":"fog","":"drizzle","":"drizzle","":"snow","":"snow","":"sleet","":"storm","":"rain","":"snow"}
  return l[glyph] || "unknown"
}
function tray(id, title, hint) {
  const name = String(id || "").toLowerCase()
  const label = String(title || "").toLowerCase()
  if (name.indexOf("voxtype") !== -1) {
    var t = (label + " " + String(hint || "")).toLowerCase()
    return /recording|listening/.test(t) ? "record" : /transcrib|process/.test(t) ? "timer" : /muted|disabled/.test(t) ? "mic-muted" : "dictation"
  }
  const apps = { "chrome":"Chrome", "google-chrome":"Chrome", "chromium":"Chromium", "1password":"1Password", "signal":"Signal", "signal-desktop":"Signal", "discord":"Discord", "slack":"Slack", "spotify":"Spotify", "steam":"Steam", "zoom":"Zoom", "obs":"OBSStudio", "obs-studio":"OBSStudio", "docker":"Docker", "thunderbird":"Thunderbird", "battle.net":"BattleNet", "jetbrains-toolbox":"JetBrainsToolbox", "obsidian":"Obsidian", "t3code":"T3CodeBadge","whatsapp":"WhatsApp","windscribe":"Windscribe","firefox":"Firefox","localsend":"LocalSend","todoist":"Todoist","notion":"Notion",
    "chatgpt":"ChatGPT", "codex":"Codex", "cursor":"Cursor", "code":"VSCode", "vscode":"VSCode",
    "google-drive":"GoogleDrive", "google-photos":"GooglePhotos", "gmail":"Gmail", "github":"GitHub",
    "youtube":"YouTube", "youtube-music":"YouTubeMusic", "x":"X", "gemini":"Gemini", "kimi":"Kimi",
    "rubymine":"RubyMine", "xbox":"Xbox", "grok":"Grok", "webflow":"Webflow", "t3-code":"T3CodeBadge"
  }
  const key = name.replace(/_status_icon_[0-9]+$/, "").replace(/[-_][0-9]+$/, "")
  if (key === "hex" || key === "anomaly.hex") return "app-Hex"
  if (key === "org.omarchy.grok" || key === "omarchy-agent-grok" || key === "grok-build" ||
      (key === "grok" && label.trim() === "grok build")) return "app-GrokBuild"
  if (key === "grok-bot" || (key === "grok" && label.trim() === "grok bot")) return "app-GrokBot"
  // Chrome-hosted web apps share the browser ID. Use the tray label to
  // distinguish OpenAI's app without changing ordinary browser items.
  if (key === "chrome" || key === "google-chrome" || key === "chromium") {
    if ([label, String(hint || "").toLowerCase()].some(function (v) {
      return /^(chatgpt|openai|chatgpt by openai|openai chatgpt)$/.test(v.trim())
    })) return "app-ChatGPT"
  }
  for (const k in apps) if (key === k || label === k || key.endsWith("."+k)) return "app-"+apps[k]
  return ""
}
