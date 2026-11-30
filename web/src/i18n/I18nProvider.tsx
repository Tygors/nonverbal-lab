import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from 'react'
import { useUrl } from '@/state/urlState'
import { dict, type Lang, type MessageKey } from './dict'

type I18nContextValue = {
  lang: Lang
  setLang: (lang: Lang) => void
  toggle: () => void
  t: (key: MessageKey) => string
  pick: (item: object, base: string) => string
}

const I18nContext = createContext<I18nContextValue | null>(null)

function storedLang(): Lang {
  try {
    const value = localStorage.getItem('nl.lang') ?? localStorage.getItem('atlas-lang-v2')
    if (value === 'zh' || value === 'en') return value
  } catch {
    // private mode
  }
  return 'en'
}

function initialLang(param: string | null): Lang {
  if (param === 'zh' || param === 'en') return param
  return storedLang()
}

export function I18nProvider({ children }: { children: ReactNode }) {
  const { params, update } = useUrl()
  const [lang, setLangState] = useState<Lang>(() => initialLang(params.get('lang')))

  useEffect(() => {
    const fromUrl = params.get('lang')
    if (fromUrl === 'zh' || fromUrl === 'en') setLangState(fromUrl)
  }, [params])

  useEffect(() => {
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en'
    try {
      localStorage.setItem('nl.lang', lang)
      localStorage.setItem('atlas-lang-v2', lang)
    } catch {
      // private mode
    }
  }, [lang])

  const setLang = useCallback(
    (next: Lang) => {
      setLangState(next)
      update({ lang: next }, { replace: true })
    },
    [update],
  )

  const toggle = useCallback(() => setLang(lang === 'zh' ? 'en' : 'zh'), [lang, setLang])

  const value = useMemo<I18nContextValue>(
    () => ({
      lang,
      setLang,
      toggle,
      t: (key) =>
        (dict[lang] as Record<string, string>)[key] ??
        (dict.en as Record<string, string>)[key] ??
        key,
      pick: (item, base) => {
        const record = item as Record<string, unknown>
        const zhValue = record[`${base}Zh`]
        const enValue = record[`${base}En`]
        const preferred = lang === 'zh' ? (zhValue ?? enValue) : (enValue ?? zhValue)
        return typeof preferred === 'string' ? preferred : ''
      },
    }),
    [lang, setLang, toggle],
  )

  return <I18nContext.Provider value={value}>{children}</I18nContext.Provider>
}

export function useI18n() {
  const value = useContext(I18nContext)
  if (!value) throw new Error('useI18n must be used inside I18nProvider')
  return value
}
