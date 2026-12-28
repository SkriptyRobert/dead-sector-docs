import { useData } from 'vitepress'
import { computed } from 'vue'

type Name = Record<string, any>
const order = ['en', 'cs', 'pl', 'de']

/** Words and numbers in the language of the page. The words come in the order of the languages above. */
export function useWords() {
  const { lang } = useData()
  const at = computed(() => Math.max(0, order.indexOf(lang.value)))
  return {
    t: (...words: string[]) => words[at.value] ?? words[0],
    n: (i: Name): string => i[order[at.value]] ?? i.en,
    num: (v: string | number) => (at.value ? String(v).replace('.', ',') : String(v).replace(',', '.'))
  }
}
