# Klickspiel – Schritt‑für‑Schritt‑Anleitung (Zukunftstag)

**Ziel:** Ein einfaches Browser‑Spiel bauen, komplett lokal – ohne Installation.  
Wir starten ganz klein und erweitern in fünf überschaubaren Schritten.

---

## 0) Vorbereitung 

1. Lege einen Ordner an, z. B. `klickspiel`.
2. Erstelle darin eine Datei **`index.html`**.
3. Öffne die Datei im Editor (z. B. VS Code, Notepad).

Wir benutzen dieses **Basis‑Gerüst** für alle Schritte (HTML & einfache Styles).  
_Am Anfang ändern wir nur den `<script>`‑Block._

```html
<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <title>Klickspiel – Schritt für Schritt</title>
  <style>
    body { font-family: Arial, sans-serif; text-align:center; margin-top:50px }
    #feld { position:relative; margin:20px auto; width:500px; height:300px; border:1px solid #ccc }
    #ziel { position:absolute; }
  </style>
</head>
<body>
  <h1>Klickspiel</h1>
  <p>Punkte: <span id="punkte">0</span> | Zeit: <span id="zeit">—</span> | Highscore: <span id="hi">0</span></p>
  <div id="feld">
    <button id="ziel">Klick mich</button>
  </div>
  <p>
    <button id="start">Start</button>
    <button id="reset">Reset</button>
  </p>

  <!-- HIER kommt jeweils der Script-Code aus den Schritten rein -->
  <script>
    // Platzhalter – wird gleich ersetzt
  </script>
</body>
</html>
```

> Öffne `index.html` im Browser und teste!

### Fragen
- Siehst du, wo die 3 Buttons definiert sind?
- Welche IDs haben die 3 Buttons?


---

## 1) Hallo Welt – Klick zeigt Meldung

**Was passiert?** Der Button reagiert auf einen Klick und zeigt eine Meldung.  

**Änderungen:** 
- Ereignis (click) → Funktion → Aktion.

Ersetze den gesamten `<script>`‑Block durch:

```html
<script>
  const ziel = document.getElementById('ziel');

  ziel.addEventListener('click', () => {
    alert('Treffer!');
  });
</script>
```

### Fragen

- Schau dir die Seite an, aus was für Elementen besteht sie?
- Was denkst du, welche Elemente kann man klicken?
- Wo siehst du Buttons?
- Wo siehst du Labels (Beschreibungstexte) oder Zähler?
- Welchen Button musst du klicken, damit etwas passiert?

> Öffne `index.html` im Browser und teste!


---

## 2) Der Button springt zufällig im Feld

**Was passiert?** Der Button wechselt seine Position zufällig innerhalb des Spielfelds.

**Änderungen:** 
- Auf Elemente der HTML Seite zugreifen
- `Math.random()`
- Positionen verändern (CSS‑Styles setzen)

Ersetze `<script>` mit:

```html
<script>
  const feld = document.getElementById('feld');
  const ziel = document.getElementById('ziel');

  function springeZufällig() {
    const maxX = feld.clientWidth  - ziel.offsetWidth;
    const maxY = feld.clientHeight - ziel.offsetHeight;
    const x = Math.random() * maxX;
    const y = Math.random() * maxY;
    ziel.style.left = x + 'px';
    ziel.style.top  = y + 'px';
  }

  ziel.addEventListener('click', () => {
    springeZufällig();
  });

  // Startposition
  springeZufällig();
</script>
```

### Fragen

- Wir haben da eine Funktionalität (Funktion) dazugefügt. Wo ist sie?
- Was denkst du, tut eine Funktion mit diesem Namen?
- Wo und wann wird sie aufgerufen?
- Warum passiert bei den andern 2 Buttons nichts?

> Öffne `index.html` im Browser per Doppelklick und teste!

- Logge die X und Y Positionen für die Fehlersuche (Debugging).
In der Funktion springeZufällig(), füge die Log Outputs dazu.
```console.log('X: ' + x); console.log('Y: ' + y);```

---

## 3) Punkte zählen

**Was passiert?** Jeder Treffer erhöht die Punktzahl und der Button springt.  

**Änderungen:** 
- Variable `score` als Zustand
- Anzeige mit `textContent` aktualisieren

```html
<script>
  const feld   = document.getElementById('feld');
  const ziel   = document.getElementById('ziel');
  const punkte = document.getElementById('punkte');
  let score = 0;

  function springeZufällig() {
    const maxX = feld.clientWidth  - ziel.offsetWidth;
    const maxY = feld.clientHeight - ziel.offsetHeight;
    ziel.style.left = (Math.random()*maxX) + 'px';
    ziel.style.top  = (Math.random()*maxY) + 'px';
  }

  ziel.addEventListener('click', () => {
    score++;
    punkte.textContent = score;
    springeZufällig();
  });

  springeZufällig();
</script>
```

### Erklärungen
- score++ bedeutet: score = score + 1

### Fragen
- Was hast du im Vergleich zu Punkt 2 dazugefügt?

> Öffne [index.html](./index.html) im Browser und teste!

- Was müsstest du ändern, damit du schon mal mit 10 Startpunkten beginnen kannst?

---

## 4) 30‑Sekunden‑Countdown + Start/Reset

**Was passiert?** Eine Runde dauert 30 Sekunden. Start beginnt die Runde, Reset setzt zurück.  

**Änderungen:**
- Zeitintervall setzen `setInterval`
- Überprüfung (`if(!running) return`)
- Zustandswechsel

```html
<script>
  const feld   = document.getElementById('feld');
  const ziel   = document.getElementById('ziel');
  const punkte = document.getElementById('punkte');
  const zeit   = document.getElementById('zeit');
  const start  = document.getElementById('start');
  const reset  = document.getElementById('reset');

  let score = 0, running = false, rest = 30, timer = null;

  function springeZufällig() {
    const maxX = feld.clientWidth  - ziel.offsetWidth;
    const maxY = feld.clientHeight - ziel.offsetHeight;
    ziel.style.left = (Math.random()*maxX) + 'px';
    ziel.style.top  = (Math.random()*maxY) + 'px';
  }

  function tick() {
    rest--; zeit.textContent = rest;
    if (rest <= 0) stop();
  }

  function startSpiel() {
    if (running) return;
    running = true;
    score = 0; punkte.textContent = score;
    rest = 30; zeit.textContent = rest;
    ziel.disabled = false;
    springeZufällig();
    timer = setInterval(tick, 1000);
  }

  function stop() {
    running = false;
    clearInterval(timer);
    ziel.disabled = true;
    alert('Zeit vorbei! Punkte: ' + score);
  }

  ziel.addEventListener('click', () => {
    if (!running) return;
    score++; punkte.textContent = score;
    springeZufällig();
  });

  start.addEventListener('click', startSpiel);
  reset.addEventListener('click', () => {
    running = false; clearInterval(timer);
    score = 0; punkte.textContent = 0;
    rest = 30; zeit.textContent = '—';
    ziel.disabled = false;
    springeZufällig();
  });

  springeZufällig();
</script>
```

### Fragen
- Welche neuen Variablen hast du dazugefügt?
- Welche neuen Funktionen hast du dazugefügt?
- Was tun diese gemäss ihrem Namen?

> Öffne [index.html](./index.html) im Browser und teste!

- Warum reagiert der Klick mich Button nicht mehr, wenn wir nicht auf Start gedrückt haben?
- Was passiert beim Klick auf Reset?
- Welche Zeile macht, dass die Zeit alle Sekunden herunterzählt?
- Passe den Code an, dass du nur 15 Sekunden Zeit hast.


---

## 5) Highscore speichern

**Was passiert?** Der beste Wert bleibt auch nach dem Neuladen erhalten.  

**Änderungen:** 
Daten im Browser speichern/lesen.

```html
<script>
  const feld   = document.getElementById('feld');
  const ziel   = document.getElementById('ziel');
  const punkte = document.getElementById('punkte');
  const zeit   = document.getElementById('zeit');
  const start  = document.getElementById('start');
  const reset  = document.getElementById('reset');
  const hiEl   = document.getElementById('hi');

  let score = 0, running = false, rest = 30, timer = null;
  let high = Number(localStorage.getItem('high') || 0);
  hiEl.textContent = high;

  function springeZufällig() {
    const maxX = feld.clientWidth  - ziel.offsetWidth;
    const maxY = feld.clientHeight - ziel.offsetHeight;
    ziel.style.left = (Math.random()*maxX) + 'px';
    ziel.style.top  = (Math.random()*maxY) + 'px';
  }

  function tick() {
    rest--; zeit.textContent = rest;
    if (rest <= 0) stop();
  }

  function startSpiel() {
    if (running) return;
    running = true;
    score = 0; punkte.textContent = score;
    rest = 30; zeit.textContent = rest;
    ziel.disabled = false;
    springeZufällig();
    timer = setInterval(tick, 1000);
  }

  function stop() {
    running = false;
    clearInterval(timer);
    ziel.disabled = true;
    if (score > high) {
      high = score;
      localStorage.setItem('high', String(high));
      hiEl.textContent = high;
      alert('Neuer Highscore: ' + high + ' 🎉');
    } else {
      alert('Zeit vorbei! Punkte: ' + score);
    }
  }

  ziel.addEventListener('click', () => {
    if (!running) return;
    score++; punkte.textContent = score;
    springeZufällig();
  });

  start.addEventListener('click', startSpiel);
  reset.addEventListener('click', () => {
    running = false; clearInterval(timer);
    score = 0; punkte.textContent = 0;
    rest = 30; zeit.textContent = '—';
    ziel.disabled = false;
    springeZufällig();
  });

  springeZufällig();
</script>
```

> Öffne [index.html](./index.html) im Browser und teste!

### Fragen
- Was hat sich an der Applikation geändert?
- Wenn du die Seite in einem anderen Tab öffnest, bleibt der Highscore gleich?
- Wo wurde der Highscore gespeichert?
- Schaue dir den Local Storage an: im Browser: 
  - Fn+F12
  - Application
  - Local Storage
  - file://
- Findest du den Wert?
- Kannst du tricksen und dir 200 Punkte geben?



---

## Mini‑Extras (frei wählbar, je 2–10 Min)

### A) Akzentfarbe & Schrift ganz schnell ändern
Ergänze/ändere oben im `<style>` nur diese Zeilen – so kann man ohne Suche alles färben:

```css
:root { --akzent: #22d3ee; }
#ziel { background: var(--akzent); border:0; color:#003047; padding:10px 14px; border-radius:999px; font-weight:bold; cursor:pointer }
body  { font-family: 'Trebuchet MS', Arial, sans-serif; }
```

> Tipp: Andere Farbe? Hex‑Code anpassen, z. B. `#a3e635` (Lime).

### B) Ziel wird mit jedem 10. Punkt kleiner (schwerer)
Füge im Klick‑Handler **nach** `score++;` ein:

```js
if (score % 2 === 0) {
  const p = Math.max(6, 14 - (score/3)*2);
  ziel.style.padding = p + 'px ' + (p+4) + 'px';
}
```

### C) Kleines Foto einblenden (sehr simpel)
1) Suche ein Bild von einem Smiley.
2) Lege das Bild mit dem Namen `ich.jpg` in den Ordner.  
3) Direkt nach den Skripts, **über** `</body>` einfügen:

```html
<div style="margin-top:8px; opacity:.8">
  <img src="ich.jpg" alt="Ich" style="width:80px; height:80px; object-fit:cover; border-radius:50%">
  <div>Ich beim Spielen</div>
</div>
```

---

## Debug‑Tipps (kurz)
- **Nichts passiert?** Datei wirklich `index.html` genannt und im Browser geöffnet?
- **Fehler finden:** `F12` → „Konsole“. Schreibe `console.log(score)` in den Klick‑Handler.
- **Button „verschwindet“:** Fenster zu klein? `#feld`‑Größe im CSS anpassen.
- **Highscore leer?** Privates/Inkognito‑Fenster speichert kein `localStorage`.

---

## Bonus‑Fragen zum Nachdenken / Diskutieren
- Wie würdest du das Spiel für 2 Spieler umbauen?

- Normalerweise unterscheidet man bei Applikationen in "Frontend" (Anzeige) und "Backend" (Logik / Datenspeicherung im Hintergrund). Hier gibt es kein Backend. Was würde man bei einer App besser im Backend speichern?
