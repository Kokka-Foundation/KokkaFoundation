import MapsHalves from '../components/MapsHalves'
import MapsName from '../components/MapsName'
import PageHeader from '../components/PageHeader'
import Rows from '../components/Rows'
import Section from '../components/Section'
import Split from '../components/Split'
import TextLink from '../components/TextLink'
import { MAPS, MISSION_STATEMENT, WHO_WE_SERVE, principles } from '../data/content'

export default function MissionPage() {
  return (
    <>
      <PageHeader title={<MapsName />}>
        <p>{MAPS.mantra}</p>
      </PageHeader>

      <Section tone="paper">
        <Split title="Our mission statement">
          <p className="text-2xl md:text-3xl font-serif leading-snug text-ink-heading">{MISSION_STATEMENT}</p>
        </Split>
      </Section>

      <Section tone="dark">
        <Split title="Our core principles" intro={<p>Two halves of one idea. Each of our projects serves one or both.</p>} />
        <div className="mt-14"><MapsHalves projects /></div>
      </Section>

      <Section tone="paper">
        <Split title="Who we serve">
          <p className="text-2xl md:text-3xl font-serif leading-snug text-ink-heading mb-6">{WHO_WE_SERVE}</p>
          <p className="text-lg leading-relaxed">We want to start in Pittsburgh. What works here, we hope to take to cities across the United States.</p>
        </Split>
      </Section>

      <Section tone="dark">
        <Split title="How we work" intro={<TextLink to="/about">Governance and limits</TextLink>}>
          <Rows rows={principles.map((p) => ({ title: p.title, body: p.body }))} />
        </Split>
      </Section>
    </>
  )
}
