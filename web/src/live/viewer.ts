import * as THREE from 'three'
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js'
import { GLTFLoader, type GLTF } from 'three/examples/jsm/loaders/GLTFLoader.js'
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js'
import { media } from '@/data/media'

export type LiveModelKey = 'facecap' | 'avaturn' | 'avatarsdk'
export type LiveCombo = { slug: string; auKeys: Record<string, number> | null }
export type LivePose = { headYaw: number; headPitch: number; gazeYaw: number; gazePitch: number }

const URLS: Record<LiveModelKey, string> = {
  facecap: media.glb('facecap'),
  avaturn: media.glb('avaturn'),
  avatarsdk: media.glb('avatarsdk'),
}
const HEADS: Record<LiveModelKey, string> = {
  facecap: 'Mesh_2',
  avaturn: 'Head_Mesh',
  avatarsdk: 'AvatarHead',
}

type Driver = {
  node: THREE.Object3D
  rest: THREE.Quaternion
  yaw: THREE.Vector3
  pitch: THREE.Vector3
}

type Rig = { head: Driver | null; neck: Driver | null; eyes: Driver[] }

const gltfCache = new Map<LiveModelKey, GLTF>()
const rigCache = new Map<LiveModelKey, Rig>()
const UP = new THREE.Vector3(0, 1, 0)
const RIGHT = new THREE.Vector3(1, 0, 0)

function quatDriver(node: THREE.Object3D): Driver {
  node.updateWorldMatrix(true, false)
  const parentQuat = new THREE.Quaternion()
  ;(node.parent ?? node).getWorldQuaternion(parentQuat)
  const inverse = parentQuat.clone().invert()
  return {
    node,
    rest: node.quaternion.clone(),
    yaw: UP.clone().applyQuaternion(inverse).normalize(),
    pitch: RIGHT.clone().applyQuaternion(inverse).normalize(),
  }
}

function rotateDriver(driver: Driver, yaw: number, pitch: number) {
  driver.node.quaternion
    .copy(driver.rest)
    .premultiply(new THREE.Quaternion().setFromAxisAngle(driver.yaw, yaw))
    .premultiply(new THREE.Quaternion().setFromAxisAngle(driver.pitch, pitch))
}

function buildRig(model: LiveModelKey, root: THREE.Object3D): Rig {
  const pick = (...names: string[]) => {
    for (const name of names) {
      const node = root.getObjectByName(name)
      if (node) return node
    }
    return null
  }
  let headNode: THREE.Object3D | null = null
  let neck: THREE.Object3D | null = null
  const eyes: THREE.Object3D[] = []
  if (model === 'facecap') {
    headNode = pick('grp_transform')
    const left = pick('grp_eyeLeft')
    const right = pick('grp_eyeRight')
    if (left) eyes.push(left)
    if (right) eyes.push(right)
  } else {
    headNode = pick('Head')
    neck = pick(model === 'avatarsdk' ? 'Neck1' : 'Neck', 'Neck')
    const left = pick('LeftEye')
    const right = pick('RightEye')
    if (left) eyes.push(left)
    if (right) eyes.push(right)
  }
  return {
    head: headNode ? quatDriver(headNode) : null,
    neck: neck ? quatDriver(neck) : null,
    eyes: eyes.map(quatDriver),
  }
}

function resetRig(rig: Rig | undefined) {
  if (!rig) return
  if (rig.head) rotateDriver(rig.head, 0, 0)
  if (rig.neck) rotateDriver(rig.neck, 0, 0)
  for (const eye of rig.eyes) rotateDriver(eye, 0, 0)
}

function bounds(object: THREE.Object3D) {
  const points: THREE.Vector3[] = []
  const vector = new THREE.Vector3()
  object.updateWorldMatrix(true, true)
  object.traverse((node) => {
    if (!(node instanceof THREE.Mesh) || !node.geometry?.attributes?.position) return
    const position = node.geometry.attributes.position
    const step = Math.max(1, Math.floor(position.count / 3000))
    for (let index = 0; index < position.count; index += step) {
      vector.fromBufferAttribute(position as THREE.BufferAttribute, index)
      node.localToWorld(vector)
      points.push(vector.clone())
    }
  })
  if (!points.length) {
    const box = new THREE.Box3().setFromObject(object)
    return { center: box.getCenter(new THREE.Vector3()), size: box.getSize(new THREE.Vector3()) }
  }
  const xs = points.map((point) => point.x).sort((a, b) => a - b)
  const ys = points.map((point) => point.y).sort((a, b) => a - b)
  const zs = points.map((point) => point.z).sort((a, b) => a - b)
  const quantile = (values: number[], fraction: number) =>
    values[Math.min(values.length - 1, Math.max(0, Math.floor(fraction * (values.length - 1))))]
  const low = { x: quantile(xs, 0.02), y: quantile(ys, 0.02), z: quantile(zs, 0.02) }
  const high = { x: quantile(xs, 0.98), y: quantile(ys, 0.98), z: quantile(zs, 0.98) }
  return {
    center: new THREE.Vector3((low.x + high.x) / 2, (low.y + high.y) / 2, (low.z + high.z) / 2),
    size: new THREE.Vector3(high.x - low.x, high.y - low.y, high.z - low.z),
  }
}

export type Viewer = {
  loadModel: (model: LiveModelKey) => Promise<void>
  setCombo: (combo: LiveCombo | null) => void
  setIntensity: (value: number) => void
  setPose: (pose: LivePose) => void
  resetPose: () => void
  dispose: () => void
}

export function createViewer({
  canvas,
  onProgress,
  onReady,
}: {
  canvas: HTMLCanvasElement
  onProgress?: (percent: number) => void
  onReady?: () => void
}): Viewer {
  let renderer: THREE.WebGLRenderer
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true })
  } catch (error) {
    throw new Error(error instanceof Error ? error.message : 'WebGL unavailable')
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))
  renderer.outputColorSpace = THREE.SRGBColorSpace
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.toneMappingExposure = 1.05

  const scene = new THREE.Scene()
  scene.background = new THREE.Color(0x0b0c10)
  const camera = new THREE.PerspectiveCamera(30, 1, 0.01, 100)
  const controls = new OrbitControls(camera, canvas)
  controls.enableDamping = true
  controls.dampingFactor = 0.08
  controls.enablePan = false

  const pmrem = new THREE.PMREMGenerator(renderer)
  const environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture
  scene.environment = environment
  scene.add(new THREE.HemisphereLight(0xffffff, 0x223344, 0.7))
  const key = new THREE.DirectionalLight(0xfff3e8, 2.4)
  key.position.set(-2, 3, 4)
  scene.add(key)
  const fill = new THREE.DirectionalLight(0xdde8ff, 1.0)
  fill.position.set(3, 1, 3)
  scene.add(fill)
  const rim = new THREE.DirectionalLight(0xffffff, 1.4)
  rim.position.set(1, 2, -4)
  scene.add(rim)

  let model: LiveModelKey = 'facecap'
  let current: THREE.Object3D | null = null
  let intensity = 0.7
  let combo: LiveCombo | null = null
  let pose: LivePose = { headYaw: 0, headPitch: 0, gazeYaw: 0, gazePitch: 0 }
  let disposed = false
  let loadToken = 0

  const frameCamera = (head: THREE.Object3D) => {
    const { center, size } = bounds(head)
    const distance = Math.max(size.y, size.x) * 2.6
    controls.target.copy(center)
    camera.position.set(center.x, center.y + size.y * 0.02, center.z + distance)
    camera.near = Math.max(0.001, distance / 100)
    camera.far = distance * 30
    camera.updateProjectionMatrix()
    controls.minDistance = distance * 0.55
    controls.maxDistance = distance * 3.5
    controls.update()
  }

  const applyPose = () => {
    const rig = rigCache.get(model)
    if (!rig) return
    const radians = Math.PI / 180
    const headYaw = pose.headYaw * radians
    const headPitch = -pose.headPitch * radians
    const gazeYaw = pose.gazeYaw * radians
    const gazePitch = -pose.gazePitch * radians
    const headShare = rig.neck ? 0.6 : 1
    if (rig.head) rotateDriver(rig.head, headYaw * headShare, headPitch * headShare)
    if (rig.neck) rotateDriver(rig.neck, headYaw * (1 - headShare), headPitch * (1 - headShare))
    for (const eye of rig.eyes) rotateDriver(eye, gazeYaw, gazePitch)
  }

  const apply = () => {
    if (!current || !combo) return
    current.traverse((node) => {
      if (!(node instanceof THREE.Mesh)) return
      if (node.morphTargetInfluences) node.morphTargetInfluences.fill(0)
    })
    const keys = combo.auKeys ?? {}
    const morphKey = (key: string) => {
      if (model === 'facecap') return key
      if (key.endsWith('_L')) return `${key.slice(0, -2)}Left`
      if (key.endsWith('_R')) return `${key.slice(0, -2)}Right`
      return key
    }
    current.traverse((node) => {
      if (!(node instanceof THREE.Mesh)) return
      const dictionary = node.morphTargetDictionary
      const influences = node.morphTargetInfluences
      if (!dictionary || !influences) return
      for (const [name, weight] of Object.entries(keys)) {
        const index = dictionary[morphKey(name)]
        if (index !== undefined) influences[index] = weight * intensity
      }
    })
  }

  const loadModel = async (next: LiveModelKey) => {
    const token = ++loadToken
    model = next
    let gltf = gltfCache.get(next)
    if (!gltf) {
      gltf = await new GLTFLoader().loadAsync(URLS[next], (event) => {
        if (event.total && onProgress) onProgress(Math.round((event.loaded / event.total) * 100))
      })
      gltfCache.set(next, gltf)
    }
    if (disposed || token !== loadToken) return
    if (current && current.parent) current.parent.remove(current)
    current = gltf.scene
    if (current.parent) current.parent.remove(current)
    scene.add(current)
    let head = current.getObjectByName(HEADS[next]) ?? null
    if (!head) {
      let best: THREE.Object3D | null = null
      let count = -1
      current.traverse((node) => {
        if (!(node instanceof THREE.Mesh)) return
        const length = node.morphTargetDictionary ? Object.keys(node.morphTargetDictionary).length : 0
        if (length > count) {
          count = length
          best = node
        }
      })
      head = best
    }
    if (!rigCache.has(next)) rigCache.set(next, buildRig(next, current))
    resetRig(rigCache.get(next))
    frameCamera(head ?? current)
    applyPose()
    apply()
    onReady?.()
  }

  const resize = () => {
    const parent = canvas.parentElement
    if (!parent) return
    const rect = parent.getBoundingClientRect()
    const width = Math.max(1, Math.floor(rect.width))
    const height = Math.max(1, Math.floor(rect.height))
    renderer.setSize(width, height, false)
    camera.aspect = width / height
    camera.updateProjectionMatrix()
  }
  const observer = new ResizeObserver(resize)
  if (canvas.parentElement) observer.observe(canvas.parentElement)
  resize()

  let animationFrame = 0
  const animate = () => {
    if (disposed) return
    controls.update()
    renderer.render(scene, camera)
    animationFrame = requestAnimationFrame(animate)
  }
  animate()

  return {
    loadModel,
    setCombo(next) {
      combo = next
      apply()
    },
    setIntensity(next) {
      intensity = Math.max(0, Math.min(1, next))
      apply()
    },
    setPose(next) {
      pose = next
      applyPose()
    },
    resetPose() {
      pose = { headYaw: 0, headPitch: 0, gazeYaw: 0, gazePitch: 0 }
      applyPose()
    },
    dispose() {
      disposed = true
      cancelAnimationFrame(animationFrame)
      observer.disconnect()
      controls.dispose()
      if (current && current.parent) current.parent.remove(current)
      scene.environment = null
      environment.dispose()
      pmrem.dispose()
      renderer.dispose()
    },
  }
}
