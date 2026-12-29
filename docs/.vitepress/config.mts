import { defineConfig } from 'vitepress'

const pages: Record<string, string[]> = {
  gameplay: ['Gameplay', 'Gameplay', 'Rozgrywka', 'Gameplay'], story: ['Story', 'Příběh', 'Historia', 'Geschichte'], factions: ['Factions', 'Strany', 'Strony', 'Fraktionen'], arsenal: ['Arsenal', 'Arzenál', 'Arsenał', 'Arsenal'], loot: ['Loot', 'Kořist', 'Łupy', 'Beute'], wounds: ['Wounds', 'Zranění', 'Rany', 'Wunden'],
  map: ['Harbour', 'Přístav', 'Port', 'Hafen'], roadmap: ['Roadmap', 'Plán', 'Plan', 'Plan'], devlog: ['Devlog', 'Deník vývoje', 'Dziennik prac', 'Tagebuch'],
  help: ['Help', 'Pomoc', 'Pomoc', 'Hilfe']
}
const nav = (i: number, dir: string) => Object.entries(pages).map(([k, names]) => ({ text: names[i], link: dir + k }))
/** Words of the frame around the pages. */
const frame = (i: number, dir: string, w: string[]) => ({
  nav: nav(i, dir), footer: { message: w[0] }, langMenuLabel: w[1], returnToTopLabel: w[2], sidebarMenuLabel: 'Menu', skipToContentLabel: w[3],
  notFound: { title: w[4], quote: w[5], linkText: w[6], linkLabel: w[6] }
})
const search = (w: string[]) => ({ translations: { button: { buttonText: w[0], buttonAriaLabel: w[0] }, modal: { noResultsText: w[1], resetButtonTitle: w[2], footer: { selectText: w[3], navigateText: w[4], closeText: w[5] } } } })
const site = 'https://skriptyrobert.github.io/dead-sector-docs/'

export default defineConfig({
  title: 'Dead Sector',
  base: '/dead-sector-docs/',
  cleanUrls: true,
  appearance: 'force-dark',
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/dead-sector-docs/icon.svg' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.googleapis.com' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' }],
    ['link', { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Barlow:wght@400;600;700&family=Courier+Prime&family=Saira+Stencil+One&display=swap' }],
    ['meta', { name: 'theme-color', content: '#a2331f' }],
    ['meta', { property: 'og:title', content: 'Dead Sector' }],
    ['meta', { property: 'og:description', content: 'You land at an abandoned harbour in a storm. You carry out what you can. You can lose all of it.' }],
    ['meta', { property: 'og:image', content: site + 'img/hero.jpg' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }]
  ],
  locales: {
    root: { label: 'English', lang: 'en', description: 'A tactical first person shooter in a harbour the sea charts gave up on.', themeConfig: { nav: nav(0, '/'), footer: { message: 'Dead Sector is in development. Pictures come from the game editor and from Blender. <a href="/dead-sector-docs/changelog">Changelog</a>' } } },
    cs: { label: 'Česky', lang: 'cs', link: '/cs/', description: 'Taktická střílečka z první osoby v přístavu, který námořní mapy vzdaly.', themeConfig: frame(1, '/cs/', ['Dead Sector je ve vývoji. Obrázky jsou z editoru hry a z Blenderu. <a href="/dead-sector-docs/cs/changelog">Změny</a>', 'Změnit jazyk', 'Nahoru', 'Přeskočit na obsah', 'Tady nic není', 'Tohle místo na mapě chybí.', 'Zpět na úvod']) },
    pl: { label: 'Polski', lang: 'pl', link: '/pl/', description: 'Taktyczna strzelanka z perspektywy pierwszej osoby w porcie, z którego zrezygnowały mapy morskie.', themeConfig: frame(2, '/pl/', ['Dead Sector powstaje. Obrazy pochodzą z edytora gry i z Blendera. <a href="/dead-sector-docs/pl/changelog">Zmiany</a>', 'Zmień język', 'Do góry', 'Przejdź do treści', 'Tu nic nie ma', 'Tego miejsca nie ma na mapie.', 'Wróć na początek']) },
    de: { label: 'Deutsch', lang: 'de', link: '/de/', description: 'Ein taktischer Ego-Shooter in einem Hafen, den die Seekarten aufgegeben haben.', themeConfig: frame(3, '/de/', ['Dead Sector ist in Entwicklung. Die Bilder stammen aus dem Editor des Spiels und aus Blender. <a href="/dead-sector-docs/de/changelog">Änderungen</a>', 'Sprache ändern', 'Nach oben', 'Zum Inhalt springen', 'Hier ist nichts', 'Dieser Ort fehlt auf der Karte.', 'Zurück zum Anfang']) }
  },
  themeConfig: {
    socialLinks: [{ icon: 'github', link: 'https://github.com/SkriptyRobert/dead-sector-docs' }],
    search: { provider: 'local', options: { locales: {
      cs: search(['Hledat', 'Nic nenalezeno pro', 'Smazat', 'otevřít', 'pohyb', 'zavřít']),
      pl: search(['Szukaj', 'Brak wyników dla', 'Wyczyść', 'otwórz', 'ruch', 'zamknij']),
      de: search(['Suchen', 'Keine Ergebnisse für', 'Löschen', 'öffnen', 'bewegen', 'schließen'])
    } } }
  }
})
