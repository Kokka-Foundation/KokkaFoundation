import { MAPS } from '../data/content'

/** "Modernization and Accountability for Public Services", set solid in the heading colour.
 *  No two-tone initials or greyed-out small words: a coloured-letter acronym is a
 *  generated-site tell (Virgil Law 5, effects with no reason). */
export default function MapsName() {
  return <>{MAPS.words.join(' ')}</>
}
