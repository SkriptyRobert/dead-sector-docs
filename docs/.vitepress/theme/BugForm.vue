<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useData } from 'vitepress'
/** The door of our server that takes reports. It stores them and writes them down as issues, players need no account. */
const door = import.meta.env.VITE_REPORT_URL as string | undefined
const words: Record<string, Record<string, string>> = {
  en: { what: 'What happened?', whatHint: 'And what should have happened instead?', steps: 'How can we make it happen too?', stepsHint: 'What you did before it, step by step. You can leave this empty.', place: 'Where was it?', placeHint: 'Mode, part of the harbour or screen of the menu', version: 'Version of the game', system: 'System and graphics card', open: 'Your report will be public. Leave out your name, e-mail and passwords.', send: 'Send report', sending: 'Sending…', done: 'Thank you, we have your report.', more: 'Report another bug', short: 'Write at least one sentence about what happened.', often: 'That was a lot of reports at once. Try again in ten minutes.', fail: 'The report did not get through. Your text is still here, try again in a while.', shut: 'The form opens together with the public test. Until then you can write on GitHub.', intro: 'Something in the game or on these pages does not work? Write it here. You need no account.' },
  cs: { what: 'Co se stalo?', whatHint: 'A co se mělo stát místo toho?', steps: 'Jak to vyvoláme i my?', stepsHint: 'Co jsi před tím dělal, krok za krokem. Můžeš nechat prázdné.', place: 'Kde to bylo?', placeHint: 'Režim, část přístavu nebo obrazovka v menu', version: 'Verze hry', system: 'Systém a grafická karta', open: 'Hlášení bude veřejné. Nepiš do něj svoje jméno, e-mail ani hesla.', send: 'Odeslat hlášení', sending: 'Odesílám…', done: 'Děkujeme, hlášení máme.', more: 'Nahlásit další chybu', short: 'Napiš aspoň jednu větu o tom, co se stalo.', often: 'To bylo moc hlášení najednou. Zkus to za deset minut.', fail: 'Hlášení neprošlo. Text ti tu zůstal, zkus to za chvíli znovu.', shut: 'Formulář otevřeme spolu s veřejným testem. Do té doby můžeš psát na GitHub.', intro: 'Nefunguje něco ve hře nebo tady na webu? Napiš to sem. Žádný účet nepotřebuješ.' },
  pl: { what: 'Co się stało?', whatHint: 'A co powinno było się stać?', steps: 'Jak możemy to powtórzyć?', stepsHint: 'Co robiłeś wcześniej, krok po kroku. Możesz zostawić puste.', place: 'Gdzie to było?', placeHint: 'Tryb, część portu albo ekran menu', version: 'Wersja gry', system: 'System i karta graficzna', open: 'Zgłoszenie będzie publiczne. Nie podawaj nazwiska, e-maila ani haseł.', send: 'Wyślij zgłoszenie', sending: 'Wysyłanie…', done: 'Dziękujemy, mamy twoje zgłoszenie.', more: 'Zgłoś kolejny błąd', short: 'Napisz przynajmniej jedno zdanie o tym, co się stało.', often: 'To było dużo zgłoszeń naraz. Spróbuj za dziesięć minut.', fail: 'Zgłoszenie nie dotarło. Tekst został na stronie, spróbuj za chwilę.', shut: 'Formularz otworzymy razem z publicznym testem. Do tego czasu możesz pisać na GitHubie.', intro: 'Coś nie działa w grze albo na tej stronie? Napisz tutaj. Konto nie jest potrzebne.' },
  de: { what: 'Was ist passiert?', whatHint: 'Und was hätte stattdessen passieren sollen?', steps: 'Wie können wir es auslösen?', stepsHint: 'Was du davor gemacht hast, Schritt für Schritt. Darf leer bleiben.', place: 'Wo war das?', placeHint: 'Modus, Teil des Hafens oder Seite im Menü', version: 'Version des Spiels', system: 'System und Grafikkarte', open: 'Die Meldung wird öffentlich. Lass Namen, E-Mail und Passwörter weg.', send: 'Meldung senden', sending: 'Wird gesendet…', done: 'Danke, wir haben deine Meldung.', more: 'Noch einen Fehler melden', short: 'Schreib wenigstens einen Satz dazu, was passiert ist.', often: 'Das waren viele Meldungen auf einmal. Versuch es in zehn Minuten noch einmal.', fail: 'Die Meldung kam nicht durch. Dein Text steht noch hier, versuch es gleich noch einmal.', shut: 'Das Formular öffnen wir zusammen mit dem öffentlichen Test. Bis dahin kannst du auf GitHub schreiben.', intro: 'Etwas im Spiel oder auf dieser Seite geht nicht? Schreib es hier auf. Ein Konto brauchst du nicht.' }
}
const { lang } = useData(); const w = computed(() => words[lang.value] ?? words.en)
const what = ref(''), steps = ref(''), place = ref(''), version = ref(''), system = ref(''), web = ref(''), state = ref<'open' | 'sending' | 'done'>('open'), wrong = ref(''); let since = 0
// The game puts its version and the system behind the #, that part never leaves the browser before the player sends the form.
onMounted(() => { since = Date.now(); const q = new URLSearchParams(location.hash.slice(1)); place.value = q.get('place') ?? ''; version.value = q.get('version') ?? ''; system.value = q.get('system') ?? '' })
async function send() {
  wrong.value = ''; if (what.value.trim().length < 10) { wrong.value = w.value.short; return } state.value = 'sending'
  try {
    const r = await fetch(door!, { method: 'POST', headers: { 'Content-Type': 'application/json' }, signal: AbortSignal.timeout(15000), body: JSON.stringify({ what: what.value, steps: steps.value, place: place.value, version: version.value, system: system.value, language: lang.value, web: web.value, seconds: Math.max(3, Math.round((Date.now() - since) / 1000)) }) })
    if (r.ok) { state.value = 'done'; what.value = steps.value = ''; return } wrong.value = r.status === 429 ? w.value.often : r.status === 400 ? w.value.short : w.value.fail
  } catch { wrong.value = w.value.fail } state.value = 'open'
}
</script>
<template>
  <p v-if="!door" class="lead"><a href="https://github.com/SkriptyRobert/dead-sector-docs/issues/new">{{ w.shut }}</a></p>
  <div v-else-if="state === 'done'" role="status"><p class="lead">{{ w.done }}</p><button type="button" @click="state = 'open'">{{ w.more }}</button></div>
  <form v-else novalidate @submit.prevent="send">
    <p class="lead">{{ w.intro }}</p>
    <label for="what">{{ w.what }}</label><p id="what-hint">{{ w.whatHint }}</p><textarea id="what" v-model="what" rows="5" maxlength="4000" required aria-describedby="what-hint" />
    <label for="steps">{{ w.steps }}</label><p id="steps-hint">{{ w.stepsHint }}</p><textarea id="steps" v-model="steps" rows="4" maxlength="3000" aria-describedby="steps-hint" />
    <label for="place">{{ w.place }}</label><p id="place-hint">{{ w.placeHint }}</p><input id="place" v-model="place" maxlength="120" aria-describedby="place-hint">
    <div class="pair"><div><label for="version">{{ w.version }}</label><input id="version" v-model="version" maxlength="40"></div><div><label for="system">{{ w.system }}</label><input id="system" v-model="system" maxlength="200"></div></div>
    <div class="web" aria-hidden="true"><label for="web">Web</label><input id="web" v-model="web" tabindex="-1" autocomplete="off"></div>
    <p class="open">{{ w.open }}</p><p v-if="wrong" class="wrong" role="alert">{{ wrong }}</p>
    <button type="submit" :disabled="state === 'sending'">{{ state === 'sending' ? w.sending : w.send }}</button>
  </form>
</template>
<style scoped>
form { max-width: 720px; } label { display: block; margin-top: 26px; font-size: 20px; font-weight: 600; } form p { margin: 2px 0 8px; color: var(--dim); }
input, textarea { width: 100%; padding: 12px 14px; background: var(--deep); color: var(--text); border: 1px solid #59656a; font: inherit; } textarea { resize: vertical; }
input:focus-visible, textarea:focus-visible, button:focus-visible { outline: 2px solid var(--phos); outline-offset: 2px; }
.pair { display: grid; grid-template-columns: 1fr 2fr; gap: 0 20px; } @media (max-width: 640px) { .pair { grid-template-columns: 1fr; } }
.web { position: absolute; left: -9999px; } form .open { margin-top: 26px; } form .wrong { color: #ffb4a4; font-weight: 600; }
button { margin-top: 12px; padding: 13px 26px; background: var(--rust); color: #fff; font-weight: 700; font-size: 18px; } button:hover { background: var(--rust2); } button:disabled { opacity: .6; }
</style>
