import { describe, expect, it } from 'vitest'
import { migrateLegacyUrl } from './legacy'

const parse = (search: string) => new URLSearchParams(search)

describe('migrateLegacyUrl', () => {
  it('maps old Atlas hash links', () => {
    const result = migrateLegacyUrl(
      '?only=lab&lang=zh',
      '#emo=happiness&src=facs&mode=video&combo=casme2_AU6+12',
    )
    const params = parse(result ?? '')
    expect(params.get('view')).toBe('atlas')
    expect(params.get('emotion')).toBe('happiness')
    expect(params.get('source')).toBe('facs')
    expect(params.get('item')).toBe('casme2_AU6+12')
    expect(params.get('lang')).toBe('zh')
  })

  it('maps movement links', () => {
    const result = migrateLegacyUrl('', '#mgroup=head&msrc=ma52&move=head_nod')
    const params = parse(result ?? '')
    expect(params.get('view')).toBe('movements')
    expect(params.get('group')).toBe('head')
    expect(params.get('item')).toBe('head_nod')
  })

  it('maps Mixamo links including the seated group', () => {
    const result = migrateLegacyUrl('?only=mixamo', '#mxgroup=seated&mx=sit_idle')
    const params = parse(result ?? '')
    expect(params.get('view')).toBe('mixamo')
    expect(params.get('group')).toBe('seated')
    expect(params.get('item')).toBe('sit_idle')
  })

  it('maps AU × movement links', () => {
    const result = migrateLegacyUrl(
      '?only=combo&lang=en',
      '#cemo=happiness&cmove=head_nod&cau=facs_AU6+12__head_nod',
    )
    const params = parse(result ?? '')
    expect(params.get('view')).toBe('au-moves')
    expect(params.get('emotion')).toBe('happiness')
    expect(params.get('movement')).toBe('head_nod')
    expect(params.get('item')).toBe('facs_AU6+12__head_nod')
  })

  it('maps live intensity from 0–100 to 0–1', () => {
    const result = migrateLegacyUrl(
      '?only=live&model=avaturn&combo=casme2_AU6+12&intensity=70&headYaw=20',
      '',
    )
    const params = parse(result ?? '')
    expect(params.get('view')).toBe('live')
    expect(params.get('model')).toBe('avaturn')
    expect(params.get('item')).toBe('casme2_AU6+12')
    expect(params.get('intensity')).toBe('0.70')
    expect(params.get('headYaw')).toBe('20')
  })

  it('leaves new URLs alone', () => {
    expect(migrateLegacyUrl('?view=atlas&item=casme2_AU6+12', '')).toBeNull()
  })
})
