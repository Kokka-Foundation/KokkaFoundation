import HeroVideo from '../components/HeroVideo'
import MapsHalves from '../components/MapsHalves'
import MapsName from '../components/MapsName'
import Section from '../components/Section'
import Split from '../components/Split'
import TextLink from '../components/TextLink'
import { CONTACT_EMAIL, DONATE_URL, HERO_VIDEO, MAPS, MISSION_STATEMENT } from '../data/content'

export default function HomePage() {
  return (
    <>
      <header
        className={`tone-dark pt-24 px-6 lg:px-8 ${HERO_VIDEO ? 'relative overflow-hidden min-h-[100svh] flex items-end' : ''}`}
      >
        {HERO_VIDEO && <HeroVideo src={HERO_VIDEO.src} poster={HERO_VIDEO.poster} />}
        <div className={`max-w-7xl mx-auto py-24 lg:py-28 ${HERO_VIDEO ? 'relative w-full pb-28 lg:pb-32' : ''}`}>
          <div className="max-w-4xl">
            <h1 className="text-4xl md:text-5xl lg:text-6xl font-serif font-normal leading-tight text-ink-heading mb-8"><MapsName /></h1>
            <p className="text-xl leading-relaxed max-w-2xl mb-10">
              {MAPS.mantra} Kokka Foundation is a Pittsburgh nonprofit working to make that true, starting here, with the hope of taking the work across the United States.
            </p>
            <TextLink to="/mission">Learn more about MAPS</TextLink>
          </div>
        </div>
      </header>

      <Section tone="paper">
        <Split title="Our mission">
          <p className="text-2xl md:text-3xl font-serif leading-snug text-ink-heading">{MISSION_STATEMENT}</p>
        </Split>
      </Section>

      <Section tone="dark">
        <h2 className="text-4xl md:text-5xl font-serif font-normal leading-tight text-ink-heading mb-14">Our core principles</h2>
        <MapsHalves />
      </Section>

      <Section tone="paper">
        <Split title="See how we can help support your organization">
          <p className="text-lg leading-relaxed mb-8">
            We want to build tools for the public agencies, schools and community organizations already doing this
            work. Tell us what you’re working on, and we’ll see where a tool, a dataset or a pair of hands
            would help.
          </p>
          <TextLink to="/get-involved">Tell us about your organization</TextLink>
        </Split>
      </Section>

      <Section tone="dark">
        <Split title="Support our work">
          <p className="text-lg leading-relaxed mb-4">
            Gifts help us get this work started. We never take money from companies we study.
          </p>
          <p className="text-sm text-ink-muted leading-relaxed mb-8">Until we receive our IRS determination, we can’t confirm that gifts are tax deductible.</p>
          <TextLink href={DONATE_URL ?? `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent('Donation')}`}>Donate</TextLink>
        </Split>
      </Section>
    </>
  )
}
