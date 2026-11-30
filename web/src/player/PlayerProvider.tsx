import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useRef,
  useState,
  type ReactNode,
} from 'react'
import type { ClipDescriptor } from '@/data/media'
import { clamp } from '@/lib/utils'

type Mode = 'video' | 'still'

type PlayerContextValue = {
  frame: number
  frames: number
  fps: number
  playing: boolean
  speed: number
  loop: boolean
  speedMin: number
  speedMax: number
  loopDefault: boolean
  toggle: () => void
  play: () => void
  pause: () => void
  seek: (frame: number, pause?: boolean) => void
  step: (delta: number) => void
  sync: () => void
  replay: () => void
  setSpeed: (speed: number) => void
  setLoop: (loop: boolean) => void
  register: (id: string, video: HTMLVideoElement | null) => void
}

const PlayerContext = createContext<PlayerContextValue | null>(null)

type Listener = () => void

export function PlayerProvider({
  descriptor,
  mode,
  resetKey,
  children,
}: {
  descriptor: ClipDescriptor
  mode: Mode
  resetKey?: string
  children: ReactNode
}) {
  const { fps, frames, loop: loopDefault, speedMin, speedMax } = descriptor
  const [frame, setFrameState] = useState(0)
  const [playing, setPlayingState] = useState(true)
  const [speed, setSpeedState] = useState(1)
  const [loop, setLoopState] = useState(loopDefault)

  const videos = useRef(new Map<string, HTMLVideoElement>())
  const listeners = useRef(new Map<string, Listener>())
  const frameRef = useRef(0)
  const playingRef = useRef(true)
  const speedRef = useRef(1)
  const loopRef = useRef(loopDefault)
  const modeRef = useRef(mode)
  const rafRef = useRef<number | null>(null)

  useEffect(() => {
    modeRef.current = mode
    if (mode === 'still') {
      playingRef.current = false
      setPlayingState(false)
      for (const video of videos.current.values()) video.pause()
    }
  }, [mode])

  const setFrame = useCallback((next: number) => {
    frameRef.current = next
    setFrameState(next)
  }, [])

  const setPlaying = useCallback((next: boolean) => {
    playingRef.current = next
    setPlayingState(next)
  }, [])

  const syncVideo = useCallback(
    (video: HTMLVideoElement) => {
      video.loop = loopRef.current
      video.playbackRate = speedRef.current
      if (video.readyState >= 1 && Number.isFinite(video.duration) && video.duration > 0) {
        const target = Math.min(frameRef.current / fps, Math.max(0, video.duration - 0.02))
        if (Math.abs(video.currentTime - target) > 0.006) {
          try {
            video.currentTime = target
          } catch {
            // not seekable yet
          }
        }
      }
      if (modeRef.current === 'video' && playingRef.current) {
        if (video.readyState >= 1) video.play().catch(() => setPlaying(false))
      } else {
        video.pause()
      }
    },
    [fps, setPlaying],
  )

  const register = useCallback(
    (id: string, video: HTMLVideoElement | null) => {
      const cleanup = listeners.current.get(id)
      if (cleanup) {
        cleanup()
        listeners.current.delete(id)
      }
      const previous = videos.current.get(id)
      if (previous && previous !== video) previous.pause()
      if (!video) {
        videos.current.delete(id)
        return
      }
      videos.current.set(id, video)

      const onMeta = () => syncVideo(video)
      const onEnded = () => {
        if (loopRef.current) return
        video.pause()
        const all = [...videos.current.values()]
        const done = all.length > 0 && all.every((v) => v.ended || (v.paused && v.currentTime >= v.duration - 0.06))
        if (done) {
          setPlaying(false)
          setFrame(frames - 1)
        }
      }
      video.addEventListener('loadedmetadata', onMeta)
      video.addEventListener('ended', onEnded)
      listeners.current.set(id, () => {
        video.removeEventListener('loadedmetadata', onMeta)
        video.removeEventListener('ended', onEnded)
      })
      if (video.readyState >= 1) onMeta()
    },
    [frames, setFrame, setPlaying, syncVideo],
  )

  const pause = useCallback(() => {
    setPlaying(false)
    for (const video of videos.current.values()) video.pause()
  }, [setPlaying])

  const play = useCallback(() => {
    if (modeRef.current === 'still') return
    setPlaying(true)
    for (const video of videos.current.values()) {
      if (video.readyState === 0) continue
      if (video.ended || video.currentTime >= video.duration - 0.03) {
        try {
          video.currentTime = 0
        } catch {
          // ignore
        }
      }
      video.play().catch(() => setPlaying(false))
    }
  }, [setPlaying])

  const toggle = useCallback(() => {
    if (playingRef.current) pause()
    else play()
  }, [pause, play])

  const seek = useCallback(
    (next: number, shouldPause = true) => {
      const clamped = clamp(Math.round(next), 0, frames - 1)
      setFrame(clamped)
      if (shouldPause) {
        setPlaying(false)
        for (const video of videos.current.values()) video.pause()
      }
      for (const video of videos.current.values()) {
        if (video.readyState >= 1) {
          const target = Math.min(clamped / fps, Math.max(0, video.duration - 0.02))
          try {
            video.currentTime = target
          } catch {
            // ignore
          }
        }
      }
    },
    [fps, frames, setFrame, setPlaying],
  )

  const step = useCallback(
    (delta: number) => {
      const active = [...videos.current.values()].find((video) => video.readyState >= 1)
      const base = active ? Math.floor(active.currentTime * fps) : frameRef.current
      seek(base + delta, true)
    },
    [fps, seek],
  )

  const sync = useCallback(() => {
    setFrame(0)
    setPlaying(true)
    for (const video of videos.current.values()) {
      if (video.readyState === 0) continue
      try {
        video.currentTime = 0
      } catch {
        // ignore
      }
      video.play().catch(() => setPlaying(false))
    }
  }, [setFrame, setPlaying])

  const replay = useCallback(() => {
    sync()
  }, [sync])

  const setSpeed = useCallback(
    (next: number) => {
      const clamped = clamp(next, speedMin, speedMax)
      speedRef.current = clamped
      setSpeedState(clamped)
      for (const video of videos.current.values()) video.playbackRate = clamped
    },
    [speedMax, speedMin],
  )

  const setLoop = useCallback((next: boolean) => {
    loopRef.current = next
    setLoopState(next)
    for (const video of videos.current.values()) video.loop = next
  }, [])

  useEffect(() => {
    setSpeedState(1)
    speedRef.current = 1
    setLoopState(loopDefault)
    loopRef.current = loopDefault
    setFrame(0)
    setPlaying(mode === 'video')
    for (const video of videos.current.values()) {
      video.loop = loopDefault
      video.playbackRate = 1
      try {
        video.currentTime = 0
      } catch {
        // ignore
      }
      if (mode === 'video' && video.readyState >= 1) video.play().catch(() => setPlaying(false))
    }
  }, [resetKey, loopDefault, mode, setFrame, setPlaying])

  useEffect(() => {
    if (!playing || mode !== 'video') {
      if (rafRef.current != null) cancelAnimationFrame(rafRef.current)
      rafRef.current = null
      return
    }
    const tick = () => {
      const active = [...videos.current.values()].find((v) => !v.paused && v.readyState >= 2)
      if (active) {
        const next = clamp(Math.floor(active.currentTime * fps), 0, frames - 1)
        if (next !== frameRef.current) setFrame(next)
      }
      rafRef.current = requestAnimationFrame(tick)
    }
    rafRef.current = requestAnimationFrame(tick)
    return () => {
      if (rafRef.current != null) cancelAnimationFrame(rafRef.current)
      rafRef.current = null
    }
  }, [fps, frames, mode, playing, setFrame])

  useEffect(() => {
    return () => {
      if (rafRef.current != null) cancelAnimationFrame(rafRef.current)
      for (const cleanup of listeners.current.values()) cleanup()
      listeners.current.clear()
      videos.current.clear()
    }
  }, [])

  const value = useMemo<PlayerContextValue>(
    () => ({
      frame,
      frames,
      fps,
      playing,
      speed,
      loop,
      speedMin,
      speedMax,
      loopDefault,
      toggle,
      play,
      pause,
      seek,
      step,
      sync,
      replay,
      setSpeed,
      setLoop,
      register,
    }),
    [
      frame,
      frames,
      fps,
      playing,
      speed,
      loop,
      speedMin,
      speedMax,
      loopDefault,
      toggle,
      play,
      pause,
      seek,
      step,
      sync,
      replay,
      setSpeed,
      setLoop,
      register,
    ],
  )

  return <PlayerContext.Provider value={value}>{children}</PlayerContext.Provider>
}

export function usePlayer() {
  const value = useContext(PlayerContext)
  if (!value) throw new Error('usePlayer must be used inside PlayerProvider')
  return value
}
