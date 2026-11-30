import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import * as TooltipPrimitive from '@radix-ui/react-tooltip'
import { Toaster } from 'sonner'
import App from './App'
import { migrateLegacyUrl } from './data/legacy'
import { I18nProvider } from './i18n/I18nProvider'
import { UrlProvider } from './state/urlState'
import './styles/theme.css'

const migrated = migrateLegacyUrl(window.location.search, window.location.hash)
if (migrated) {
  window.history.replaceState(null, '', `${window.location.pathname}${migrated}`)
}

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: Infinity,
      gcTime: Infinity,
      refetchOnWindowFocus: false,
      retry: 1,
    },
  },
})

const root = document.getElementById('root')
if (!root) throw new Error('Missing #root')

createRoot(root).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <UrlProvider>
        <I18nProvider>
          <TooltipPrimitive.Provider delayDuration={200}>
            <App />
            <Toaster
              theme="dark"
              position="bottom-right"
              closeButton
              toastOptions={{
                style: {
                  background: '#11141a',
                  border: '1px solid #262c36',
                  color: '#eef0f5',
                  fontSize: '12px',
                },
              }}
            />
          </TooltipPrimitive.Provider>
        </I18nProvider>
      </UrlProvider>
    </QueryClientProvider>
  </StrictMode>,
)
